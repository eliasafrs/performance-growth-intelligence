#!/usr/bin/env python3
"""Integrações do PGI que os conectores MCP oficiais não cobrem (ADR 0005).

Somente biblioteca padrão do Python 3.9+. Um cliente por execução.

Comandos:
  pedidos-resumo   --cliente SLUG
      Lê data/imports/{cliente}/pedidos-confirmados.csv, valida e grava um resumo agregado
      (sem dados pessoais) em data/processed/{cliente}/pedidos-resumo.csv.

  meta-conversoes  --cliente SLUG [--desde AAAA-MM-DD] [--test-event-code CODIGO] [--send]
      Monta eventos Purchase da Conversions API do Meta a partir dos pedidos confirmados.
      Sem --send: só simula e grava uma prévia (sem telefone, só contagens) em
      data/processed/{cliente}/meta-conversoes-previa.json. Nada sai da máquina.
      Com --send: envia ao conjunto de dados (Pixel) do cliente. É ação de execução
      (nível 5): os hooks bloqueiam enquanto a execução estiver desligada e exigem
      aprovação registrada quando ligada.

Credenciais: ficam no arquivo .env na raiz do repositório (fora do Git), com o prefixo do
cliente em maiúsculas e "_" no lugar de "-". Exemplo para entre-irmaos:
  ENTRE_IRMAOS_META_DATASET_ID=...
  ENTRE_IRMAOS_META_CAPI_TOKEN=...
Veja .env.example. Este script nunca imprime nem grava os valores.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import hashlib
import json
import os
import re
import sys
import urllib.error
import urllib.request
from collections import defaultdict
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Any, Iterable

ROOT = Path(__file__).resolve().parent.parent
SLUG_RE = re.compile(r"^[a-z0-9][a-z0-9\-]*$")
META_API_VERSION_DEFAULT = "v26.0"  # versão citada na documentação oficial em 2026-12-17
BRT = dt.timezone(dt.timedelta(hours=-3))  # Brasília, sem horário de verão desde 2019

CANAIS = {"whatsapp", "ifood", "balcao", "site", "telefone", "outro"}
ORIGENS = {
    "instagram", "facebook", "google", "indicacao", "ifood", "passou_na_frente",
    "cliente_antigo", "outro", "nao_perguntado",
}
STATUS = {"confirmado", "cancelado"}
COLUNAS = [
    "pedido_id", "data", "hora", "canal", "valor_total", "taxa_entrega",
    "origem_declarada", "bairro", "telefone", "consentimento_marketing", "status",
]


class ErroDeDados(Exception):
    pass


# ---------------------------------------------------------------------------
# Utilidades
# ---------------------------------------------------------------------------
def validar_slug(slug: str) -> str:
    if not SLUG_RE.match(slug) or slug == "_template":
        raise ErroDeDados(f"Cliente inválido: {slug!r}. Use o slug da pasta clients/.")
    return slug


def prefixo_env(slug: str) -> str:
    return slug.upper().replace("-", "_")


def carregar_env(caminho: Path | None = None) -> dict[str, str]:
    """Lê um .env simples (CHAVE=valor). Variáveis do sistema têm prioridade."""
    valores: dict[str, str] = {}
    caminho = caminho or ROOT / ".env"
    if caminho.exists():
        for linha in caminho.read_text(encoding="utf-8").splitlines():
            linha = linha.strip()
            if not linha or linha.startswith("#") or "=" not in linha:
                continue
            chave, valor = linha.split("=", 1)
            valores[chave.strip()] = valor.strip().strip("'\"")
    valores.update({k: v for k, v in os.environ.items() if k.startswith("PGI_") or "_META_" in k})
    return valores


def decimal_br(texto: str, campo: str, linha: int) -> Decimal:
    t = (texto or "").strip().replace("R$", "").replace(" ", "")
    if not t:
        return Decimal("0")
    if "," in t:
        t = t.replace(".", "").replace(",", ".")
    try:
        valor = Decimal(t)
    except InvalidOperation as exc:
        raise ErroDeDados(f"Linha {linha}: {campo} inválido ({texto!r}).") from exc
    if valor < 0:
        raise ErroDeDados(f"Linha {linha}: {campo} negativo.")
    return valor


def normalizar_telefone(texto: str) -> str | None:
    """Telefone brasileiro em dígitos com 55 na frente, como a Conversions API pede antes do hash."""
    digitos = re.sub(r"\D", "", texto or "")
    if not digitos:
        return None
    if digitos.startswith("0"):
        digitos = digitos.lstrip("0")
    if len(digitos) in (10, 11):
        digitos = "55" + digitos
    if not (digitos.startswith("55") and len(digitos) in (12, 13)):
        return None
    return digitos


def sha256(texto: str) -> str:
    return hashlib.sha256(texto.encode("utf-8")).hexdigest()


# ---------------------------------------------------------------------------
# Pedidos confirmados
# ---------------------------------------------------------------------------
def ler_pedidos(caminho: Path) -> list[dict[str, Any]]:
    if not caminho.exists():
        raise ErroDeDados(
            f"Arquivo não encontrado: {caminho.relative_to(ROOT) if caminho.is_relative_to(ROOT) else caminho}. "
            "Copie templates/pedidos-confirmados.csv para essa pasta e preencha."
        )
    with caminho.open(encoding="utf-8-sig", newline="") as fh:
        amostra = fh.read(2048)
        fh.seek(0)
        delimitador = ";" if amostra.count(";") > amostra.count(",") else ","
        leitor = csv.DictReader(fh, delimiter=delimitador)
        faltando = [c for c in COLUNAS if c not in (leitor.fieldnames or [])]
        if faltando:
            raise ErroDeDados(f"Colunas faltando no CSV: {', '.join(faltando)}.")
        pedidos, vistos = [], set()
        for n, bruto in enumerate(leitor, start=2):
            r = {k: (bruto.get(k) or "").strip() for k in COLUNAS}
            if not any(r.values()):
                continue
            if not r["pedido_id"]:
                raise ErroDeDados(f"Linha {n}: pedido_id vazio.")
            if r["pedido_id"] in vistos:
                raise ErroDeDados(f"Linha {n}: pedido_id repetido ({r['pedido_id']}).")
            vistos.add(r["pedido_id"])
            try:
                data = dt.date.fromisoformat(r["data"])
            except ValueError as exc:
                raise ErroDeDados(f"Linha {n}: data deve ser AAAA-MM-DD.") from exc
            hora = r["hora"] or "12:00"
            if not re.match(r"^\d{1,2}:\d{2}$", hora):
                raise ErroDeDados(f"Linha {n}: hora deve ser HH:MM.")
            canal = r["canal"].lower()
            if canal not in CANAIS:
                raise ErroDeDados(f"Linha {n}: canal {canal!r} fora da lista {sorted(CANAIS)}.")
            origem = (r["origem_declarada"] or "nao_perguntado").lower()
            if origem not in ORIGENS:
                raise ErroDeDados(f"Linha {n}: origem_declarada {origem!r} fora da lista {sorted(ORIGENS)}.")
            status = (r["status"] or "confirmado").lower()
            if status not in STATUS:
                raise ErroDeDados(f"Linha {n}: status deve ser confirmado ou cancelado.")
            h, m = (int(x) for x in hora.split(":"))
            pedidos.append({
                "pedido_id": r["pedido_id"],
                "data": data,
                "momento": dt.datetime(data.year, data.month, data.day, h, m, tzinfo=BRT),
                "canal": canal,
                "valor_total": decimal_br(r["valor_total"], "valor_total", n),
                "taxa_entrega": decimal_br(r["taxa_entrega"], "taxa_entrega", n),
                "origem_declarada": origem,
                "bairro": r["bairro"],
                "telefone": r["telefone"],
                "consentimento": r["consentimento_marketing"].lower() in ("sim", "s", "yes"),
                "status": status,
            })
    return pedidos


def resumir(pedidos: Iterable[dict[str, Any]]) -> list[dict[str, Any]]:
    """Agrega por semana ISO, canal e origem declarada. Sem dados pessoais."""
    grupos: dict[tuple, dict[str, Any]] = defaultdict(lambda: {"pedidos": 0, "receita": Decimal("0")})
    for p in pedidos:
        if p["status"] != "confirmado":
            continue
        ano, semana, _ = p["data"].isocalendar()
        chave = (f"{ano}-S{semana:02d}", p["canal"], p["origem_declarada"])
        grupos[chave]["pedidos"] += 1
        grupos[chave]["receita"] += p["valor_total"]
    linhas = []
    for (semana, canal, origem), v in sorted(grupos.items()):
        ticket = (v["receita"] / v["pedidos"]).quantize(Decimal("0.01")) if v["pedidos"] else Decimal("0")
        linhas.append({
            "semana": semana, "canal": canal, "origem_declarada": origem,
            "pedidos": v["pedidos"], "receita": f"{v['receita']:.2f}", "ticket_medio": f"{ticket:.2f}",
            "origem_do_dado": "CONFIRMADO (pedidos) / DECLARADO (origem)",
        })
    return linhas


# ---------------------------------------------------------------------------
# Conversions API do Meta
# ---------------------------------------------------------------------------
JANELA_META = dt.timedelta(days=7)  # event_time até 7 dias antes do envio (doc oficial, 2026-12-17)


def montar_eventos_meta(pedidos: Iterable[dict[str, Any]], slug: str, desde: dt.date | None = None,
                        agora: dt.datetime | None = None) -> tuple[list[dict[str, Any]], dict[str, int]]:
    agora = agora or dt.datetime.now(dt.timezone.utc)
    eventos, contagem = [], defaultdict(int)
    for p in pedidos:
        if p["momento"] < agora - JANELA_META:
            contagem["mais_de_7_dias"] += 1
            continue
        if p["momento"] > agora:
            contagem["data_no_futuro"] += 1
            continue
        if desde and p["data"] < desde:
            contagem["fora_do_periodo"] += 1
            continue
        if p["status"] != "confirmado":
            contagem["cancelados"] += 1
            continue
        if not p["consentimento"]:
            contagem["sem_consentimento"] += 1
            continue
        tel = normalizar_telefone(p["telefone"])
        if not tel:
            contagem["sem_telefone_valido"] += 1
            continue
        eventos.append({
            "event_name": "Purchase",
            "event_time": int(p["momento"].timestamp()),
            "event_id": f"{slug}-{p['pedido_id']}",
            # A documentação de eventos offline pede physical_store para todo evento offline.
            "action_source": "physical_store",
            "user_data": {"ph": [sha256(tel)], "country": [sha256("br")]},
            "custom_data": {
                "currency": "BRL",
                "value": float(p["valor_total"]),
                "order_id": p["pedido_id"],
                "delivery_category": "home_delivery" if p["canal"] in ("whatsapp", "ifood", "site", "telefone") else "in_store",
            },
        })
        contagem["prontos"] += 1
    return eventos, dict(contagem)


def enviar_meta(eventos: list[dict[str, Any]], dataset_id: str, token: str, versao: str,
                test_event_code: str | None = None) -> list[dict[str, Any]]:
    """Envia em lotes de até 1000 eventos. O token vai no corpo, nunca na URL."""
    if not re.match(r"^\d+$", dataset_id):
        raise ErroDeDados("ID do conjunto de dados (Pixel) inválido no .env.")
    url = f"https://graph.facebook.com/{versao}/{dataset_id}/events"
    respostas = []
    for i in range(0, len(eventos), 1000):
        corpo: dict[str, Any] = {"data": eventos[i:i + 1000], "access_token": token}
        if test_event_code:
            corpo["test_event_code"] = test_event_code
        req = urllib.request.Request(url, data=json.dumps(corpo).encode("utf-8"), method="POST",
                                     headers={"Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                respostas.append(json.loads(resp.read().decode("utf-8")))
        except urllib.error.HTTPError as exc:
            detalhe = exc.read().decode("utf-8", "replace")[:500]
            raise ErroDeDados(f"O Meta recusou o envio (HTTP {exc.code}): {detalhe}") from exc
    return respostas


# ---------------------------------------------------------------------------
# Linha de comando
# ---------------------------------------------------------------------------
def caminhos(slug: str) -> tuple[Path, Path]:
    entrada = ROOT / "data" / "imports" / slug / "pedidos-confirmados.csv"
    saida = ROOT / "data" / "processed" / slug
    return entrada, saida


def cmd_pedidos_resumo(args: argparse.Namespace) -> int:
    slug = validar_slug(args.cliente)
    entrada, saida = caminhos(slug)
    linhas = resumir(ler_pedidos(entrada))
    saida.mkdir(parents=True, exist_ok=True)
    destino = saida / "pedidos-resumo.csv"
    with destino.open("w", encoding="utf-8", newline="") as fh:
        campos = ["semana", "canal", "origem_declarada", "pedidos", "receita", "ticket_medio", "origem_do_dado"]
        w = csv.DictWriter(fh, fieldnames=campos)
        w.writeheader()
        w.writerows(linhas)
    total = sum(x["pedidos"] for x in linhas)
    print(f"{total} pedidos confirmados em {len(linhas)} grupos. Resumo: {destino.relative_to(ROOT)}")
    return 0


def cmd_meta_conversoes(args: argparse.Namespace) -> int:
    slug = validar_slug(args.cliente)
    entrada, saida = caminhos(slug)
    desde = dt.date.fromisoformat(args.desde) if args.desde else None
    eventos, contagem = montar_eventos_meta(ler_pedidos(entrada), slug, desde)
    saida.mkdir(parents=True, exist_ok=True)
    previa = {
        "cliente": slug,
        "gerado_em": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
        "modo": "envio" if args.send else "simulacao",
        "contagem": contagem,
        "valor_total_prontos": round(sum(e["custom_data"]["value"] for e in eventos), 2),
        "exemplo_sem_dados_pessoais": (
            {k: v for k, v in eventos[0].items() if k != "user_data"} if eventos else None
        ),
    }
    (saida / "meta-conversoes-previa.json").write_text(json.dumps(previa, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"modo": previa["modo"], "contagem": contagem,
                      "valor_total_prontos": previa["valor_total_prontos"]}, ensure_ascii=False))
    if not args.send:
        print("Simulação: nada foi enviado. Para enviar é preciso --send e aprovação registrada.")
        return 0
    if not eventos:
        print("Nenhum evento pronto para envio.")
        return 0
    env = carregar_env()
    pre = prefixo_env(slug)
    dataset_id, token = env.get(f"{pre}_META_DATASET_ID", ""), env.get(f"{pre}_META_CAPI_TOKEN", "")
    if not dataset_id or not token:
        raise ErroDeDados(f"Faltam {pre}_META_DATASET_ID e/ou {pre}_META_CAPI_TOKEN no .env (veja .env.example).")
    versao = env.get("PGI_META_API_VERSION", META_API_VERSION_DEFAULT)
    respostas = enviar_meta(eventos, dataset_id, token, versao, args.test_event_code)
    recebidos = sum(int(r.get("events_received", 0)) for r in respostas)
    print(f"Meta confirmou {recebidos} de {len(eventos)} eventos.")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Integrações do PGI (ADR 0005).")
    sub = parser.add_subparsers(dest="comando", required=True)
    p1 = sub.add_parser("pedidos-resumo", help="Valida e resume os pedidos confirmados.")
    p1.add_argument("--cliente", required=True)
    p1.set_defaults(func=cmd_pedidos_resumo)
    p2 = sub.add_parser("meta-conversoes", help="Prepara (ou envia, com --send) pedidos à Conversions API.")
    p2.add_argument("--cliente", required=True)
    p2.add_argument("--desde", help="Só pedidos a partir desta data (AAAA-MM-DD).")
    p2.add_argument("--test-event-code", help="Código de teste do Gerenciador de Eventos.")
    p2.add_argument("--send", action="store_true", help="Envia de verdade (ação de execução).")
    p2.set_defaults(func=cmd_meta_conversoes)
    args = parser.parse_args(argv)
    try:
        return args.func(args)
    except ErroDeDados as exc:
        print(f"Erro: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
