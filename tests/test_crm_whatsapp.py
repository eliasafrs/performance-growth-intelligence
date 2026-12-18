"""Testes do CRM leve com WhatsApp: código de origem, cruzamento pedido x clique e coletor PHP.
Somente biblioteca padrão; nenhum teste sai da máquina (o teste do PHP usa um servidor local)."""
from __future__ import annotations

import datetime as dt
import importlib.util
import json
import shutil
import socket
import subprocess
import tempfile
import time
import unittest
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COLETOR = ROOT / "integrations" / "coletor-whatsapp"

spec = importlib.util.spec_from_file_location("pgi_integrations", ROOT / "integrations" / "pgi_integrations.py")
pgi = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pgi)

CAB = ("pedido_id;data;hora;canal;valor_total;taxa_entrega;origem_declarada;bairro;telefone;"
       "consentimento_marketing;status;codigo_origem\n")
CAB_CLIQUES = "codigo;data_hora;origem;gclid;gbraid;wbraid;fbc;fbp;utm_source;utm_medium;utm_campaign;utm_content;utm_term\n"


class CodigoTest(unittest.TestCase):
    def test_extrai_codigo(self):
        self.assertEqual(pgi.extrair_codigo("Olá! Quero fazer um pedido (cód. G-7K2M)"), "G-7K2M")
        self.assertEqual(pgi.extrair_codigo("g-7k2m"), "G-7K2M")
        self.assertEqual(pgi.extrair_codigo("M 7K2M"), "M-7K2M")
        self.assertEqual(pgi.extrair_codigo("m7k2m"), "M-7K2M")
        self.assertIsNone(pgi.extrair_codigo(""))
        self.assertIsNone(pgi.extrair_codigo("X-7K2M"))
        self.assertIsNone(pgi.extrair_codigo("G-0000"))

    def test_planilha_antiga_sem_codigo_continua_valida(self):
        tmp = Path(tempfile.mkdtemp())
        try:
            arq = tmp / "p.csv"
            arq.write_text(CAB.replace(";codigo_origem", "") +
                           "P1;2026-12-20;20:00;whatsapp;40,00;7,00;instagram;Itaim;;nao;confirmado\n", encoding="utf-8")
            p = pgi.ler_pedidos(arq)
            self.assertIsNone(p[0]["codigo_origem"])
        finally:
            shutil.rmtree(tmp, ignore_errors=True)


class PlanilhaGoogleTest(unittest.TestCase):
    def test_data_e_hora_do_google_planilhas(self):
        tmp = Path(tempfile.mkdtemp())
        try:
            arq = tmp / "p.csv"
            arq.write_text(CAB.replace(";", ",") +
                           'P1,20/12/2026,9:15:00,whatsapp,"45,90","7,00",google,Itaim,,nao,confirmado,G-7K2M\n', encoding="utf-8")
            p = pgi.ler_pedidos(arq)[0]
            self.assertEqual(p["data"], dt.date(2026, 12, 20))
            self.assertEqual((p["momento"].hour, p["momento"].minute), (9, 15))
            self.assertEqual(str(p["valor_total"]), "45.90")
        finally:
            shutil.rmtree(tmp, ignore_errors=True)


class AtribuicaoTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.ontem = dt.datetime.now(pgi.BRT).date() - dt.timedelta(days=1)
        d = self.ontem.isoformat()
        (self.tmp / "pedidos.csv").write_text(CAB +
            f"P1;{d};20:15;whatsapp;45,90;7,00;google;Itaim;(11) 98765-4321;sim;confirmado;G-7K2M\n"
            f"P2;{d};20:30;whatsapp;30,00;7,00;instagram;Itaim;11987654322;sim;confirmado;cód. m-abcd\n"
            f"P3;{d};21:00;whatsapp;50,00;7,00;indicacao;Itaim;;nao;confirmado;\n"
            f"P4;{d};21:10;whatsapp;40,00;7,00;instagram;Itaim;;nao;confirmado;I-ZZZZ\n"
            f"P5;{d};21:20;whatsapp;40,00;7,00;instagram;Itaim;;nao;cancelado;G-7K2M\n"
            f"P6;{d};21:30;whatsapp;25,00;7,00;google;Itaim;;nao;confirmado;G-QQQQ\n",
            encoding="utf-8")
        cl = self.tmp / "cliques"
        cl.mkdir()
        (cl / f"cliques-{d[:7]}.csv").write_text(CAB_CLIQUES +
            f"G-7K2M;{d} 20:05:00;google;Cj0KCQabc;;;;;google;cpc;delivery-itaim;;hamburguer\n"
            f"M-ABCD;{d} 20:20:00;meta;;;;fb.1.1700000000000.IwAR123;fb.1.1.2;instagram;paid;direct;;\n"
            f"S-HHHH;{d} 19:00:00;site;;;;;;;;;;\n"
            f"G-QQQQ;{d} 22:00:00;google;Cj0Kzzz;;;;;google;cpc;x;;\n",
            encoding="utf-8")
        self.pedidos = pgi.ler_pedidos(self.tmp / "pedidos.csv")
        self.cliques = pgi.ler_cliques(cl)

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def origem(self, pid):
        p = next(x for x in self.pedidos if x["pedido_id"] == pid)
        return pgi.atribuir(p, self.cliques)

    def test_atribuicao(self):
        self.assertEqual(self.origem("P1")["origem_atribuida"], "google_ads")
        self.assertEqual(self.origem("P1")["classificacao"], "RASTREADO")
        self.assertEqual(self.origem("P2")["origem_atribuida"], "meta_ads")
        a3 = self.origem("P3")
        self.assertEqual((a3["origem_atribuida"], a3["classificacao"]), ("declarado_indicacao", "DECLARADO"))
        a4 = self.origem("P4")  # código sem clique baixado: vale a letra
        self.assertEqual((a4["origem_atribuida"], a4["evidencia"]), ("instagram_bio", "prefixo_do_codigo"))
        a6 = self.origem("P6")  # clique depois do pedido: não confiar no código
        self.assertEqual(a6["classificacao"], "DECLARADO")

    def test_vendas_por_origem_sem_dados_pessoais(self):
        linhas = pgi.vendas_por_origem(self.pedidos, self.cliques)
        google = next(l for l in linhas if l["origem_atribuida"] == "google_ads")
        self.assertEqual((google["pedidos"], google["cliques_whatsapp"]), (1, 2))
        self.assertEqual(google["receita"], "45.90")
        self.assertEqual(google["pedidos_por_100_cliques"], "50.0")
        self.assertEqual(sum(l["pedidos"] for l in linhas), 5)  # P5 cancelado fora
        texto = json.dumps(linhas)
        for proibido in ("98765", "Itaim", "Cj0K", "IwAR", "7K2M"):
            self.assertNotIn(proibido, texto)

    def test_meta_recebe_fbc_sem_hash(self):
        eventos, contagem = pgi.montar_eventos_meta(self.pedidos, "entre-irmaos", cliques=self.cliques)
        por_id = {e["custom_data"]["order_id"]: e for e in eventos}
        self.assertEqual(set(por_id), {"P1", "P2"})
        self.assertEqual(por_id["P2"]["user_data"]["fbc"], "fb.1.1700000000000.IwAR123")
        self.assertEqual(por_id["P2"]["user_data"]["fbp"], "fb.1.1.2")
        self.assertNotIn("fbc", por_id["P1"]["user_data"])
        self.assertEqual(contagem["com_fbc"], 1)

    def test_meta_sem_cliques_igual_ao_anterior(self):
        eventos, _ = pgi.montar_eventos_meta(self.pedidos, "entre-irmaos")
        self.assertTrue(all(set(e["user_data"]) == {"ph", "country"} for e in eventos))

    def test_google_offline(self):
        linhas, contagem = pgi.montar_conversoes_google(self.pedidos, self.cliques, "Pedido confirmado")
        self.assertEqual(len(linhas), 1)
        self.assertEqual(linhas[0]["Google Click ID"], "Cj0KCQabc")
        self.assertEqual(linhas[0]["Conversion Value"], "45.90")
        self.assertEqual(linhas[0]["Conversion Currency"], "BRL")
        self.assertEqual(linhas[0]["Order ID"], "P1")
        self.assertEqual(contagem["cancelados"], 1)

    def test_google_offline_exige_consentimento(self):
        for p in self.pedidos:
            p["consentimento"] = False
        linhas, contagem = pgi.montar_conversoes_google(self.pedidos, self.cliques, "Pedido confirmado")
        self.assertEqual(linhas, [])
        self.assertEqual(contagem["sem_consentimento"], 1)


def porta_livre() -> int:
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


class SemRedirecionar(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None


@unittest.skipUnless(shutil.which("php"), "PHP não instalado")
class ColetorPhpTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.site = self.tmp / "public_html"
        self.site.mkdir()
        shutil.copy(COLETOR / "wa.php", self.site / "wa.php")
        (self.site / "config.php").write_text(
            "<?php return ['whatsapp' => '55 (11) 99999-0000', 'mensagem' => 'Olá! Quero fazer um pedido'];",
            encoding="utf-8")
        self.porta = porta_livre()
        self.srv = subprocess.Popen(["php", "-S", f"127.0.0.1:{self.porta}", "-t", str(self.site)],
                                    stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        for _ in range(50):
            try:
                socket.create_connection(("127.0.0.1", self.porta), timeout=0.2).close()
                break
            except OSError:
                time.sleep(0.1)

    def tearDown(self):
        self.srv.terminate()
        self.srv.wait(timeout=5)
        shutil.rmtree(self.tmp, ignore_errors=True)

    def abrir(self, query: str) -> str:
        opener = urllib.request.build_opener(SemRedirecionar, urllib.request.ProxyHandler({}))
        try:
            opener.open(f"http://127.0.0.1:{self.porta}/wa.php?{query}", timeout=5)
        except urllib.error.HTTPError as e:
            self.assertEqual(e.code, 302)
            return e.headers["Location"]
        self.fail("sem redirecionamento")

    def test_redireciona_e_grava_fora_da_pasta_publica(self):
        loc = self.abrir("gclid=Cj0KCQabc&utm_source=google&utm_medium=cpc&utm_campaign=delivery")
        self.assertTrue(loc.startswith("https://wa.me/5511999990000?text="))
        texto = urllib.parse.unquote(loc.split("text=", 1)[1])
        codigo = pgi.extrair_codigo(texto)
        self.assertTrue(codigo and codigo.startswith("G-"), texto)
        self.abrir("o=ig")
        self.abrir("fbclid=IwAR9&utm_source=instagram&utm_medium=paid")
        self.abrir("o=<script>")
        loc_msg = self.abrir("o=site&msg=" + urllib.parse.quote("Pedido: 2x X-Burguer\nTotal R$ 50,00"))
        texto_msg = urllib.parse.unquote(loc_msg.split("text=", 1)[1])
        self.assertTrue(texto_msg.startswith("Pedido: 2x X-Burguer\nTotal R$ 50,00\n(cód. S-"), texto_msg)
        arquivos = list((self.tmp / "pgi-dados").glob("cliques-*.csv"))
        self.assertEqual(len(arquivos), 1)
        self.assertEqual(list(self.site.glob("*.csv")), [])
        cliques = pgi.ler_cliques(self.tmp / "pgi-dados")
        self.assertEqual(len(cliques), 5)
        self.assertEqual(cliques[codigo]["gclid"], "Cj0KCQabc")
        origens = sorted(c["origem_atribuida"] for c in cliques.values())
        self.assertEqual(origens, ["google_ads", "instagram_bio", "meta_ads", "site", "site"])
        meta = next(c for c in cliques.values() if c["origem_atribuida"] == "meta_ads")
        self.assertRegex(meta["fbc"], r"^fb\.1\.\d{13}\.IwAR9$")
        gravado = arquivos[0].read_text(encoding="utf-8")
        self.assertNotIn("<", gravado)
        self.assertNotIn("X-Burguer", gravado)  # texto do carrinho não é gravado


if __name__ == "__main__":
    unittest.main()


class ChatwootTest(unittest.TestCase):
    def falso_get(self, base, token, caminho, params=None):
        self.chamadas.append((caminho, params))
        if caminho.endswith("/conversations"):
            if params["page"] > 1:
                return {"data": {"payload": []}}
            return {"data": {"payload": [
                {"id": 11, "display_id": 7, "labels": ["pago"], "last_activity_at": 1797600000,
                 "custom_attributes": {"valor_pedido": "45,90", "taxa_entrega": "7", "origem_declarada": "instagram",
                                       "bairro": "Itaim", "consentimento_marketing": "sim"},
                 "meta": {"sender": {"phone_number": "+5511987654321"}}},
                {"id": 12, "display_id": 8, "labels": ["pago"], "last_activity_at": 1797600000,
                 "custom_attributes": {"valor_pedido": "30,00", "consentimento_marketing": "nao"},
                 "meta": {"sender": {"phone_number": "+5511987654322"}}},
                {"id": 13, "display_id": 9, "labels": ["pago"], "custom_attributes": {}},  # sem valor: fora
                {"id": 14, "display_id": 10, "labels": ["novo"], "custom_attributes": {"valor_pedido": "10"}},
            ]}}
        if "/conversations/11/" in caminho:
            return {"payload": [
                {"message_type": 0, "created_at": 1, "content": "Oi, quero pedir",
                 "content_attributes": {"referral": {"ctwa_clid": "ARAkLkA8rmlFeiCktEJQ", "source_type": "ad"}}},
                {"message_type": 1, "created_at": 2, "content": "Olá!"},
            ]}
        return {"payload": [{"message_type": 0, "created_at": 1, "content": "Olá! Quero fazer um pedido\n(cód. S-7K2M)"}]}

    def test_exporta_pedidos_pagos(self):
        self.chamadas = []
        linhas = pgi.pedidos_do_chatwoot("https://cw.exemplo", "tok", "1", get=self.falso_get)
        self.assertEqual([l["pedido_id"] for l in linhas], ["CW-7", "CW-8"])
        a, b = linhas
        self.assertEqual(a["ctwa_clid"], "ARAkLkA8rmlFeiCktEJQ")
        self.assertEqual(a["telefone"], "+5511987654321")
        self.assertEqual(b["telefone"], "")  # sem consentimento não exporta telefone
        self.assertEqual(b["codigo_origem"], "S-7K2M")
        self.assertEqual(b["origem_declarada"], "nao_perguntado")

    def test_arquivo_do_chatwoot_vira_evento_business_messaging(self):
        self.chamadas = []
        linhas = pgi.pedidos_do_chatwoot("https://cw.exemplo", "tok", "1", get=self.falso_get)
        tmp = Path(tempfile.mkdtemp())
        try:
            arq = tmp / "pedidos-chatwoot.csv"
            import csv
            agora = dt.datetime.now(pgi.BRT) - dt.timedelta(hours=2)
            for l in linhas:
                l["data"], l["hora"] = agora.strftime("%Y-%m-%d"), agora.strftime("%H:%M")
            with arq.open("w", encoding="utf-8", newline="") as fh:
                w = csv.DictWriter(fh, fieldnames=pgi.COLUNAS + pgi.COLUNAS_OPCIONAIS, delimiter=";")
                w.writeheader(); w.writerows(linhas)
            pedidos = pgi.ler_pedidos(arq)
            eventos, contagem = pgi.montar_eventos_meta(pedidos, "entre-irmaos", waba_id="123456")
            self.assertEqual(len(eventos), 1)  # só o com consentimento
            e = eventos[0]
            self.assertEqual(e["action_source"], "business_messaging")
            self.assertEqual(e["messaging_channel"], "whatsapp")
            self.assertEqual(e["user_data"]["ctwa_clid"], "ARAkLkA8rmlFeiCktEJQ")
            self.assertEqual(e["user_data"]["whatsapp_business_account_id"], "123456")
            self.assertEqual(contagem["com_ctwa_clid"], 1)
            sem_waba, _ = pgi.montar_eventos_meta(pedidos, "entre-irmaos")
            self.assertEqual(sem_waba[0]["action_source"], "physical_store")
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
