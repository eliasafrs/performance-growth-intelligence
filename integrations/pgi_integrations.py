#!/usr/bin/env python3
"""Integrações do PGI que os conectores MCP oficiais não cobrem (ADR 0005).

Somente biblioteca padrão do Python 3.9+. Um cliente por execução.

Comandos:
  pedidos-resumo   --cliente SLUG
      Lê data/imports/{cliente}/pedidos-confirmados.csv, valida e grava um resumo agregado
      (sem dados pessoais) em data/processed/{cliente}/pedidos-resumo.csv.

  vendas-por-origem --cliente SLUG
      Cruza os pedidos confirmados com os cliques do coletor de WhatsApp
      (data/imports/{cliente}/cliques/*.csv, baixados do cPanel) pelo código de origem e grava
      vendas, receita e cliques por origem em data/processed/{cliente}/vendas-por-origem.csv.

  google-conversoes --cliente SLUG [--conversao NOME] [--desde AAAA-MM-DD]
      Gera o arquivo de conversões offline do Google Ads (pedidos ligados a um gclid) em
      data/processed/{cliente}/google-conversoes-offline.csv. Só gera o arquivo: o envio é feito
      por uma pessoa no Google Ads, depois de aprovado.

  chatwoot-pedidos --cliente SLUG [--etiqueta pago]
      Lê no Chatwoot do cliente (somente leitura) as conversas com a etiqueta de pedido pago e grava
      data/imports/{cliente}/pedidos-chatwoot.csv no mesmo formato da planilha, com o código de origem
      da 1ª mensagem e o ctwa_clid de anúncios Click-to-WhatsApp. Os outros comandos leem as duas fontes.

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
# Colunas opcionais: planilhas antigas sem elas continuam válidas.
COLUNAS_OPCIONAIS = ["codigo_origem", "ctwa_clid"]

# Coletor de cliques (integrations/coletor-whatsapp/wa.php): letra do código -> origem.
CODIGO_RE = re.compile(r"\b([SIFNMGO])-([2-9A-HJ-NP-Z]{4})\b")
ORIGEM_POR_LETRA = {
    "S": "site", "I": "instagram_bio", "F": "facebook_pagina", "N": "google_perfil",
    "M": "meta_ads", "G": "google_ads", "O": "outro_link",
}
ORIGEM_DO_COLETOR = {
    "site": "site", "ig": "instagram_bio", "fb": "facebook_pagina", "gmb": "google_perfil",
    "meta": "meta_ads", "google": "google_ads", "outro": "outro_link",
}
COLUNAS_CLIQUE = [
    "codigo", "data_hora", "origem", "gclid", "gbraid", "wbraid", "fbc", "fbp",
    "utm_source", "utm_medium", "utm_campaign", "utm_content", "utm_term",
]
JANELA_CLIQUE_PEDIDO = dt.timedelta(days=30)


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
    valores.update({k: v for k, v in os.environ.items() if k.startswith("PGI_") or any(x in k for x in ("_META_", "_CHATWOOT_", "_WHATSAPP_"))})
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
            r = {k: (bruto.get(k) or "").strip() for k in COLUNAS + COLUNAS_OPCIONAIS}
            if not any(r[k] for k in COLUNAS):
                continue
            if not r["pedido_id"]:
                raise ErroDeDados(f"Linha {n}: pedido_id vazio.")
            if r["pedido_id"] in vistos:
                raise ErroDeDados(f"Linha {n}: pedido_id repetido ({r['pedido_id']}).")
            vistos.add(r["pedido_id"])
            data = ler_data(r["data"])
            if data is None:
                raise ErroDeDados(f"Linha {n}: data deve ser AAAA-MM-DD ou DD/MM/AAAA.")
            hora = re.sub(r"^(\d{1,2}:\d{2}):\d{2}$", r"\1", r["hora"] or "12:00")  # aceita HH:MM:SS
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
                "codigo_origem": extrair_codigo(r["codigo_origem"]),
                "ctwa_clid": re.sub(r"[^A-Za-z0-9_\-]", "", r["ctwa_clid"])[:500] or None,
            })
    return pedidos


def ler_data(texto: str) -> dt.date | None:
    """Aceita AAAA-MM-DD e DD/MM/AAAA (formato do Google Planilhas em português)."""
    t = (texto or "").strip()
    for fmt in ("%Y-%m-%d", "%d/%m/%Y", "%d/%m/%y"):
        try:
            return dt.datetime.strptime(t, fmt).date()
        except ValueError:
            continue
    return None


def extrair_codigo(texto: str) -> str | None:
    """Acha o código do coletor (ex.: G-7K2M) no texto anotado, aceitando minúsculas e espaços."""
    t = re.sub(r"\s+", "", (texto or "").upper()).replace("–", "-")
    m = CODIGO_RE.search(t)
    if m:
        return f"{m.group(1)}-{m.group(2)}"
    m = re.fullmatch(r"([SIFNMGO])([2-9A-HJ-NP-Z]{4})", t)
    return f"{m.group(1)}-{m.group(2)}" if m else None


# ---------------------------------------------------------------------------
# Cliques do coletor de WhatsApp e atribuição
# ---------------------------------------------------------------------------
def ler_cliques(pasta: Path) -> dict[str, dict[str, Any]]:
    """Lê todos os cliques-*.csv baixados do cPanel. Retorna por código."""
    cliques: dict[str, dict[str, Any]] = {}
    if not pasta.is_dir():
        return cliques
    for arq in sorted(pasta.glob("*.csv")):
        with arq.open(encoding="utf-8-sig", newline="") as fh:
            leitor = csv.DictReader(fh, delimiter=";")
            faltando = [c for c in ("codigo", "data_hora", "origem") if c not in (leitor.fieldnames or [])]
            if faltando:
                raise ErroDeDados(f"{arq.name}: colunas faltando ({', '.join(faltando)}).")
            for n, bruto in enumerate(leitor, start=2):
                c = {k: (bruto.get(k) or "").strip() for k in COLUNAS_CLIQUE}
                codigo = extrair_codigo(c["codigo"])
                if not codigo:
                    continue
                try:
                    momento = dt.datetime.strptime(c["data_hora"], "%Y-%m-%d %H:%M:%S").replace(tzinfo=BRT)
                except ValueError as exc:
                    raise ErroDeDados(f"{arq.name}, linha {n}: data_hora deve ser AAAA-MM-DD HH:MM:SS.") from exc
                c["codigo"], c["momento"] = codigo, momento
                c["origem_atribuida"] = ORIGEM_DO_COLETOR.get(c["origem"].lower(), "outro_link")
                cliques[codigo] = c
    return cliques


def atribuir(pedido: dict[str, Any], cliques: dict[str, dict[str, Any]]) -> dict[str, Any]:
    """Origem de um pedido. Código casado com clique = RASTREADO; senão, o que o cliente disse = DECLARADO."""
    codigo = pedido.get("codigo_origem")
    if codigo:
        clique = cliques.get(codigo)
        if clique and clique["momento"] <= pedido["momento"] + dt.timedelta(minutes=5) \
                and pedido["momento"] - clique["momento"] <= JANELA_CLIQUE_PEDIDO:
            return {"origem_atribuida": clique["origem_atribuida"], "classificacao": "RASTREADO",
                    "evidencia": "clique", "clique": clique}
        if not clique:
            # Código veio de um link nosso, mas o clique não está nos arquivos baixados.
            return {"origem_atribuida": ORIGEM_POR_LETRA[codigo[0]], "classificacao": "RASTREADO",
                    "evidencia": "prefixo_do_codigo", "clique": None}
        # Clique fora da janela ou depois do pedido: código reaproveitado; não confiar.
    return {"origem_atribuida": f"declarado_{pedido['origem_declarada']}", "classificacao": "DECLARADO",
            "evidencia": "resposta_do_cliente", "clique": None}


def vendas_por_origem(pedidos: Iterable[dict[str, Any]], cliques: dict[str, dict[str, Any]]) -> list[dict[str, Any]]:
    """Agrega por mês e origem atribuída. Sem dados pessoais nem identificadores de clique."""
    grupos: dict[tuple, dict[str, Any]] = defaultdict(lambda: {"pedidos": 0, "receita": Decimal("0"), "cliques": 0})
    for p in pedidos:
        if p["status"] != "confirmado":
            continue
        a = atribuir(p, cliques)
        chave = (p["data"].strftime("%Y-%m"), a["origem_atribuida"], a["classificacao"])
        grupos[chave]["pedidos"] += 1
        grupos[chave]["receita"] += p["valor_total"]
    for c in cliques.values():
        chave = (c["momento"].strftime("%Y-%m"), c["origem_atribuida"], "RASTREADO")
        grupos[chave]["cliques"] += 1
    linhas = []
    for (mes, origem, classe), v in sorted(grupos.items()):
        conv = f"{v['pedidos'] / v['cliques'] * 100:.1f}" if v["cliques"] else ""
        ticket = (v["receita"] / v["pedidos"]).quantize(Decimal("0.01")) if v["pedidos"] else Decimal("0")
        linhas.append({
            "mes": mes, "origem_atribuida": origem, "classificacao": classe,
            "cliques_whatsapp": v["cliques"], "pedidos": v["pedidos"], "receita": f"{v['receita']:.2f}",
            "ticket_medio": f"{ticket:.2f}", "pedidos_por_100_cliques": conv,
        })
    return linhas


def montar_conversoes_google(pedidos: Iterable[dict[str, Any]], cliques: dict[str, dict[str, Any]],
                             conversao: str, desde: dt.date | None = None) -> tuple[list[dict[str, str]], dict[str, int]]:
    """Linhas no formato de importação de conversões offline por clique (gclid)."""
    linhas, contagem = [], defaultdict(int)
    for p in pedidos:
        if p["status"] != "confirmado":
            contagem["cancelados"] += 1
            continue
        if desde and p["data"] < desde:
            contagem["fora_do_periodo"] += 1
            continue
        a = atribuir(p, cliques)
        clique = a["clique"]
        if not clique or not clique.get("gclid"):
            if clique and (clique.get("gbraid") or clique.get("wbraid")):
                contagem["so_gbraid_wbraid"] += 1
            else:
                contagem["sem_gclid"] += 1
            continue
        if not p["consentimento"]:
            contagem["sem_consentimento"] += 1
            continue
        linhas.append({
            "Google Click ID": clique["gclid"],
            "Conversion Name": conversao,
            "Conversion Time": p["momento"].strftime("%Y-%m-%d %H:%M:%S"),
            "Conversion Value": f"{p['valor_total']:.2f}",
            "Conversion Currency": "BRL",
            "Order ID": p["pedido_id"],
        })
        contagem["prontos"] += 1
    return linhas, dict(contagem)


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
                        agora: dt.datetime | None = None,
                        cliques: dict[str, dict[str, Any]] | None = None,
                        waba_id: str | None = None) -> tuple[list[dict[str, Any]], dict[str, int]]:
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
        user_data: dict[str, Any] = {"ph": [sha256(tel)], "country": [sha256("br")]}
        clique = atribuir(p, cliques)["clique"] if cliques else None
        if clique and clique.get("fbc"):
            user_data["fbc"] = clique["fbc"]  # a Meta pede fbc e fbp sem hash
            contagem["com_fbc"] += 1
        if clique and clique.get("fbp"):
            user_data["fbp"] = clique["fbp"]
        evento: dict[str, Any] = {
            "event_name": "Purchase",
            "event_time": int(p["momento"].timestamp()),
            "event_id": f"{slug}-{p['pedido_id']}",
            # A documentação de eventos offline pede physical_store para todo evento offline.
            "action_source": "physical_store",
            "user_data": user_data,
            "custom_data": {
                "currency": "BRL",
                "value": float(p["valor_total"]),
                "order_id": p["pedido_id"],
                "delivery_category": "home_delivery" if p["canal"] in ("whatsapp", "ifood", "site", "telefone") else "in_store",
            },
        }
        if p.get("ctwa_clid") and waba_id:
            # Conversions API for Business Messaging: venda ligada ao anúncio Click-to-WhatsApp.
            evento["action_source"] = "business_messaging"
            evento["messaging_channel"] = "whatsapp"
            user_data["whatsapp_business_account_id"] = waba_id
            user_data["ctwa_clid"] = p["ctwa_clid"]
            contagem["com_ctwa_clid"] += 1
        eventos.append(evento)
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
    linhas = resumir(ler_pedidos_cliente(slug))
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


def ler_pedidos_cliente(slug: str) -> list[dict[str, Any]]:
    """Planilha da loja + pedidos exportados do Chatwoot (se houver). pedido_id não pode repetir."""
    entrada, _ = caminhos(slug)
    chatwoot = entrada.parent / "pedidos-chatwoot.csv"
    pedidos = ler_pedidos(entrada) if entrada.exists() or not chatwoot.exists() else []
    if chatwoot.exists():
        ids = {p["pedido_id"] for p in pedidos}
        for p in ler_pedidos(chatwoot):
            if p["pedido_id"] in ids:
                raise ErroDeDados(f"pedido_id {p['pedido_id']} está na planilha e no Chatwoot.")
            pedidos.append(p)
    return pedidos


# ---------------------------------------------------------------------------
# Chatwoot (somente leitura)
# ---------------------------------------------------------------------------
def chatwoot_get(base: str, token: str, caminho: str, params: dict[str, Any] | None = None) -> Any:
    from urllib.parse import urlencode
    url = base.rstrip("/") + caminho + ("?" + urlencode(params, doseq=True) if params else "")
    req = urllib.request.Request(url, headers={"api_access_token": token, "Accept": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        raise ErroDeDados(f"O Chatwoot recusou a leitura (HTTP {exc.code}).") from exc


def _num_br(v: Any) -> str:
    if v in (None, ""):
        return ""
    return str(v).replace("R$", "").strip()


def pedidos_do_chatwoot(base: str, token: str, conta: str, etiqueta: str = "pago",
                        get=chatwoot_get) -> list[dict[str, str]]:
    """Conversas com a etiqueta de pedido pago -> linhas no formato de pedidos-confirmados.csv.

    Atributos personalizados da conversa (criados no Chatwoot): valor_pedido, taxa_entrega,
    origem_declarada, bairro, consentimento_marketing. O telefone vem do contato e só é exportado
    com consentimento_marketing = sim.
    """
    linhas, pagina = [], 1
    while True:
        dados = get(base, token, f"/api/v1/accounts/{conta}/conversations",
                    {"status": "all", "labels[]": [etiqueta], "page": pagina})
        conversas = (dados.get("data") or {}).get("payload") or []
        if not conversas:
            break
        for c in conversas:
            if etiqueta not in (c.get("labels") or []):
                continue
            attrs = c.get("custom_attributes") or {}
            valor = _num_br(attrs.get("valor_pedido"))
            if not valor:
                continue  # sem valor não é venda confirmada
            msgs = get(base, token, f"/api/v1/accounts/{conta}/conversations/{c['id']}/messages").get("payload") or []
            recebidas = sorted((m for m in msgs if m.get("message_type") == 0), key=lambda m: m.get("created_at") or 0)
            primeira = recebidas[0] if recebidas else {}
            referral = ((primeira.get("content_attributes") or {}).get("referral")) or {}
            for m in recebidas:  # o referral pode vir só na mensagem que abriu a conversa
                r = (m.get("content_attributes") or {}).get("referral")
                if r:
                    referral = r
                    break
            momento = dt.datetime.fromtimestamp(int(c.get("last_activity_at") or c.get("created_at") or 0), BRT)
            consent = str(attrs.get("consentimento_marketing") or "").lower() in ("sim", "s", "true", "yes")
            sender = ((c.get("meta") or {}).get("sender") or {})
            origem = str(attrs.get("origem_declarada") or "nao_perguntado").lower()
            linhas.append({
                "pedido_id": f"CW-{c.get('display_id') or c['id']}",
                "data": momento.strftime("%Y-%m-%d"), "hora": momento.strftime("%H:%M"),
                "canal": "whatsapp", "valor_total": valor, "taxa_entrega": _num_br(attrs.get("taxa_entrega")),
                "origem_declarada": origem if origem in ORIGENS else "outro",
                "bairro": str(attrs.get("bairro") or "")[:80],
                "telefone": (sender.get("phone_number") or "") if consent else "",
                "consentimento_marketing": "sim" if consent else "nao",
                "status": "confirmado",
                "codigo_origem": extrair_codigo(primeira.get("content") or "") or "",
                "ctwa_clid": str(referral.get("ctwa_clid") or ""),
            })
        pagina += 1
        if pagina > 200:
            break
    return linhas


def cmd_chatwoot_pedidos(args: argparse.Namespace) -> int:
    slug = validar_slug(args.cliente)
    env = carregar_env()
    pre = prefixo_env(slug)
    base, token, conta = (env.get(f"{pre}_CHATWOOT_URL", ""), env.get(f"{pre}_CHATWOOT_TOKEN", ""),
                          env.get(f"{pre}_CHATWOOT_CONTA", ""))
    if not (base and token and conta):
        raise ErroDeDados(f"Faltam {pre}_CHATWOOT_URL, {pre}_CHATWOOT_TOKEN e/ou {pre}_CHATWOOT_CONTA no .env.")
    if not base.startswith("https://"):
        raise ErroDeDados("O endereço do Chatwoot precisa ser https://.")
    linhas = pedidos_do_chatwoot(base, token, conta, args.etiqueta)
    entrada, _ = caminhos(slug)
    entrada.parent.mkdir(parents=True, exist_ok=True)
    destino = entrada.parent / "pedidos-chatwoot.csv"
    with destino.open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=COLUNAS + COLUNAS_OPCIONAIS, delimiter=";")
        w.writeheader()
        w.writerows(linhas)
    com_ad = sum(1 for l in linhas if l["ctwa_clid"])
    print(f"{len(linhas)} pedidos pagos lidos do Chatwoot ({com_ad} vindos de anúncio Click-to-WhatsApp). "
          f"Arquivo: {destino.relative_to(ROOT)}")
    return 0


def pasta_cliques(slug: str) -> Path:
    return ROOT / "data" / "imports" / slug / "cliques"


def cmd_vendas_por_origem(args: argparse.Namespace) -> int:
    slug = validar_slug(args.cliente)
    entrada, saida = caminhos(slug)
    cliques = ler_cliques(pasta_cliques(slug))
    linhas = vendas_por_origem(ler_pedidos_cliente(slug), cliques)
    saida.mkdir(parents=True, exist_ok=True)
    destino = saida / "vendas-por-origem.csv"
    with destino.open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["mes", "origem_atribuida", "classificacao", "cliques_whatsapp",
                                           "pedidos", "receita", "ticket_medio", "pedidos_por_100_cliques"])
        w.writeheader()
        w.writerows(linhas)
    rastreados = sum(x["pedidos"] for x in linhas if x["classificacao"] == "RASTREADO")
    total = sum(x["pedidos"] for x in linhas)
    print(f"{total} pedidos confirmados ({rastreados} com origem RASTREADA), {len(cliques)} cliques lidos. "
          f"Arquivo: {destino.relative_to(ROOT)}")
    return 0


def cmd_google_conversoes(args: argparse.Namespace) -> int:
    slug = validar_slug(args.cliente)
    entrada, saida = caminhos(slug)
    desde = dt.date.fromisoformat(args.desde) if args.desde else None
    linhas, contagem = montar_conversoes_google(ler_pedidos_cliente(slug), ler_cliques(pasta_cliques(slug)),
                                                args.conversao, desde)
    saida.mkdir(parents=True, exist_ok=True)
    destino = saida / "google-conversoes-offline.csv"
    campos = ["Google Click ID", "Conversion Name", "Conversion Time", "Conversion Value",
              "Conversion Currency", "Order ID"]
    with destino.open("w", encoding="utf-8", newline="") as fh:
        fh.write("Parameters:TimeZone=America/Sao_Paulo\n")
        w = csv.DictWriter(fh, fieldnames=campos)
        w.writeheader()
        w.writerows(linhas)
    print(json.dumps({"contagem": contagem}, ensure_ascii=False))
    print(f"Arquivo gerado (nada foi enviado): {destino.relative_to(ROOT)}. "
          "O envio ao Google Ads é feito por uma pessoa, depois de aprovado.")
    return 0


def cmd_meta_conversoes(args: argparse.Namespace) -> int:
    slug = validar_slug(args.cliente)
    entrada, saida = caminhos(slug)
    desde = dt.date.fromisoformat(args.desde) if args.desde else None
    waba = carregar_env().get(f"{prefixo_env(slug)}_WHATSAPP_WABA_ID") or None
    eventos, contagem = montar_eventos_meta(ler_pedidos_cliente(slug), slug, desde,
                                            cliques=ler_cliques(pasta_cliques(slug)), waba_id=waba)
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
    p3 = sub.add_parser("vendas-por-origem", help="Cruza pedidos e cliques do coletor de WhatsApp.")
    p3.add_argument("--cliente", required=True)
    p3.set_defaults(func=cmd_vendas_por_origem)
    p4 = sub.add_parser("google-conversoes", help="Gera o arquivo de conversões offline do Google Ads (não envia).")
    p4.add_argument("--cliente", required=True)
    p4.add_argument("--conversao", default="Pedido confirmado", help="Nome exato da ação de conversão no Google Ads.")
    p4.add_argument("--desde", help="Só pedidos a partir desta data (AAAA-MM-DD).")
    p4.set_defaults(func=cmd_google_conversoes)
    p5 = sub.add_parser("chatwoot-pedidos", help="Lê no Chatwoot as conversas com pedido pago (somente leitura).")
    p5.add_argument("--cliente", required=True)
    p5.add_argument("--etiqueta", default="pago", help="Etiqueta do Chatwoot que marca pedido pago.")
    p5.set_defaults(func=cmd_chatwoot_pedidos)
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
