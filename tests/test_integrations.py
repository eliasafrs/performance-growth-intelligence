"""Testes das integrações (ADR 0005). Somente biblioteca padrão; nenhum teste acessa a rede."""
from __future__ import annotations

import datetime as dt
import hashlib
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
HOOKS = ROOT / ".claude" / "hooks"

spec = importlib.util.spec_from_file_location("pgi_integrations", ROOT / "integrations" / "pgi_integrations.py")
pgi = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pgi)

CSV_OK = (
    "pedido_id;data;hora;canal;valor_total;taxa_entrega;origem_declarada;bairro;telefone;consentimento_marketing;status\n"
    "P1;{hoje};20:15;whatsapp;45,90;7,00;instagram;Itaim;(11) 98765-4321;sim;confirmado\n"
    "P2;{hoje};20:30;whatsapp;30,00;7,00;indicacao;Itaim;11987654322;nao;confirmado\n"
    "P3;{hoje};21:00;ifood;52,50;0;ifood;Itaim;;nao;confirmado\n"
    "P4;{hoje};21:10;whatsapp;40,00;7,00;instagram;Itaim;11987654323;sim;cancelado\n"
    "P5;{antigo};20:00;whatsapp;35,00;7,00;facebook;Itaim;11987654324;sim;confirmado\n"
)


class PoliticaDeConectoresTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        (self.tmp / "clients").mkdir()
        self.env = dict(os.environ, CLAUDE_PROJECT_DIR=str(self.tmp))

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def hook(self, name, tool_name, tool_input=None):
        event = {"session_id": "s1", "tool_name": tool_name, "tool_input": tool_input or {}}
        p = subprocess.run([sys.executable, str(HOOKS / name)], input=json.dumps(event),
                           capture_output=True, text=True, env=self.env, timeout=20)
        self.assertEqual(p.returncode, 0, p.stderr)
        return json.loads(p.stdout)["hookSpecificOutput"]["permissionDecision"] if p.stdout.strip() else None

    def both(self, tool_name, tool_input=None):
        """Decisão combinada dos dois hooks de PreToolUse."""
        return self.hook("pre-execution-check", tool_name, tool_input) or self.hook("approval-validator", tool_name, tool_input)

    def test_politica_valida(self):
        data = json.loads((HOOKS / "integrations-policy.json").read_text(encoding="utf-8"))
        self.assertEqual(set(data["servidores"]), {"meta_ads", "google_ads", "google_analytics"})
        for server, cfg in data["servidores"].items():
            self.assertTrue(cfg["leitura"], server)
            for pattern in cfg["leitura"]:
                re.compile(pattern)

    def test_leitura_meta_passa(self):
        for tool in ("ads_get_ad_accounts", "ads_insights_performance_trend", "ads_get_dataset_quality",
                     "ads_catalog_get_products"):
            with self.subTest(tool=tool):
                self.assertIsNone(self.both(f"mcp__meta_ads__{tool}", {"ad_account_id": "act_1"}))

    def test_escrita_meta_bloqueada(self):
        for tool in ("ads_create_campaign", "ads_create_ad_set", "ads_create_ad", "ads_update_entity",
                     "ads_activate_entity", "ads_catalog_create"):
            with self.subTest(tool=tool):
                self.assertEqual(self.both(f"mcp__meta_ads__{tool}"), "deny")

    def test_ferramenta_desconhecida_bloqueada(self):
        self.assertEqual(self.both("mcp__meta_ads__ads_novidade_qualquer"), "deny")
        self.assertEqual(self.both("mcp__google_analytics__delete_property"), "deny")

    def test_google_ads_leitura_e_escrita(self):
        for tool in ("search", "search_search", "list_accessible_customers", "customers_list_accessible_customers",
                     "get_resource_metadata", "metadata_get_resource_metadata"):
            with self.subTest(tool=tool):
                self.assertIsNone(self.both(f"mcp__google_ads__{tool}", {"customer_id": "123"}))
        for tool in ("create_asset", "assets_create_asset", "upload_video_asset", "manage_labels",
                     "labels_manage_label_associations"):
            with self.subTest(tool=tool):
                self.assertEqual(self.both(f"mcp__google_ads__{tool}"), "deny")

    def test_ga4_leitura(self):
        for tool in ("run_report", "get_account_summaries", "run_realtime_report"):
            with self.subTest(tool=tool):
                self.assertIsNone(self.both(f"mcp__google_analytics__{tool}"))

    def test_outros_conectores_continuam_bloqueados(self):
        self.assertEqual(self.both("mcp__meta-ads__get_campaigns"), "deny")  # servidor não oficial
        self.assertEqual(self.both("mcp__whatsapp__list_chats"), "deny")
        self.assertEqual(self.both("mcp__hubspot__get_deals"), "deny")

    def test_credencial_em_conector_bloqueada(self):
        token = "EAAB" + "z" * 40
        self.assertEqual(self.both("mcp__meta_ads__ads_get_ad_accounts", {"access_token": token}), "deny")

    def test_script_em_simulacao_passa_e_envio_bloqueia(self):
        base = "python integrations/pgi_integrations.py meta-conversoes --cliente entre-irmaos"
        self.assertIsNone(self.both("Bash", {"command": base}))
        self.assertIsNone(self.both("Bash", {"command": "python integrations/pgi_integrations.py pedidos-resumo --cliente entre-irmaos"}))
        self.assertEqual(self.both("Bash", {"command": base + " --send"}), "deny")


class ConfiguracaoTest(unittest.TestCase):
    def test_mcp_json(self):
        data = json.loads((ROOT / ".mcp.json").read_text(encoding="utf-8"))
        servers = data["mcpServers"]
        self.assertEqual(set(servers), {"meta_ads", "google_ads", "google_analytics"})
        self.assertEqual(servers["meta_ads"]["url"], "https://mcp.facebook.com/ads")
        # Nenhum valor fixo de credencial: só referências a variáveis de ambiente.
        for name, cfg in servers.items():
            for key, value in (cfg.get("env") or {}).items():
                with self.subTest(server=name, key=key):
                    self.assertTrue(value.startswith("${") or "/" in value, value)

    def test_google_ads_somente_leitura(self):
        text = (ROOT / "integrations/google-ads/tools_config.yaml").read_text(encoding="utf-8")
        self.assertRegex(text, r"(?m)^\s+assets:\s*false\s*$")
        self.assertRegex(text, r"(?m)^\s+labels:\s*false\s*$")

    def test_settings(self):
        s = json.loads((ROOT / ".claude/settings.json").read_text(encoding="utf-8"))
        self.assertEqual(set(s["enabledMcpjsonServers"]), {"meta_ads", "google_ads", "google_analytics"})
        deny = set(s["permissions"]["deny"])
        for item in ("mcp__meta_ads__ads_create_campaign", "mcp__meta_ads__ads_update_entity",
                     "mcp__google_ads__create_asset", "Edit(./.mcp.json)", "Read(./.env)"):
            self.assertIn(item, deny)

    def test_execucao_continua_desligada(self):
        policy = json.loads((HOOKS / "execution-policy.json").read_text(encoding="utf-8"))
        self.assertFalse(policy["execution_enabled"])

    def test_env_example_sem_valores(self):
        for line in (ROOT / ".env.example").read_text(encoding="utf-8").splitlines():
            if line.strip() and not line.startswith("#"):
                self.assertTrue(line.rstrip().endswith("="), line)

    def test_adr_0005(self):
        text = (ROOT / "docs/decisions/0005-integracoes-com-plataformas.md").read_text(encoding="utf-8")
        self.assertIn("Substitui", text)
        self.assertIn("0004", text)


class PedidosTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.hoje = dt.datetime.now(pgi.BRT).date()
        self.csv = self.tmp / "pedidos.csv"
        self.csv.write_text(CSV_OK.format(hoje=(self.hoje - dt.timedelta(days=1)).isoformat(),
                                          antigo=(self.hoje - dt.timedelta(days=30)).isoformat()), encoding="utf-8")

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def test_le_e_resume_sem_dados_pessoais(self):
        pedidos = pgi.ler_pedidos(self.csv)
        self.assertEqual(len(pedidos), 5)
        linhas = pgi.resumir(pedidos)
        self.assertEqual(sum(l["pedidos"] for l in linhas), 4)  # cancelado fora
        texto = json.dumps(linhas)
        self.assertNotIn("98765", texto)
        self.assertNotIn("Itaim", texto)

    def test_valor_brasileiro(self):
        self.assertEqual(str(pgi.decimal_br("R$ 1.234,56", "v", 1)), "1234.56")
        self.assertEqual(str(pgi.decimal_br("45.90", "v", 1)), "45.90")
        with self.assertRaises(pgi.ErroDeDados):
            pgi.decimal_br("abc", "v", 1)

    def test_telefone(self):
        self.assertEqual(pgi.normalizar_telefone("(11) 98765-4321"), "5511987654321")
        self.assertEqual(pgi.normalizar_telefone("+55 11 3333-4444"), "551133334444")
        self.assertIsNone(pgi.normalizar_telefone("123"))
        self.assertIsNone(pgi.normalizar_telefone(""))

    def test_erros_de_planilha(self):
        ruim = self.tmp / "ruim.csv"
        ruim.write_text("pedido_id;data\nP1;2026-01-01\n", encoding="utf-8")
        with self.assertRaises(pgi.ErroDeDados):
            pgi.ler_pedidos(ruim)
        ruim.write_text(CSV_OK.splitlines()[0] + "\nP1;ontem;20:00;whatsapp;10;0;instagram;x;;nao;confirmado\n", encoding="utf-8")
        with self.assertRaises(pgi.ErroDeDados):
            pgi.ler_pedidos(ruim)
        ruim.write_text(CSV_OK.splitlines()[0] + "\nP1;2026-01-01;20:00;telepatia;10;0;instagram;x;;nao;confirmado\n", encoding="utf-8")
        with self.assertRaises(pgi.ErroDeDados):
            pgi.ler_pedidos(ruim)

    def test_eventos_meta_so_com_consentimento_e_hash(self):
        eventos, contagem = pgi.montar_eventos_meta(pgi.ler_pedidos(self.csv), "entre-irmaos")
        self.assertEqual(len(eventos), 1)
        self.assertEqual(contagem, {"prontos": 1, "sem_consentimento": 2, "cancelados": 1, "mais_de_7_dias": 1})
        e = eventos[0]
        self.assertEqual(e["event_name"], "Purchase")
        self.assertEqual(e["action_source"], "physical_store")
        self.assertEqual(e["event_id"], "entre-irmaos-P1")
        self.assertEqual(e["custom_data"]["currency"], "BRL")
        self.assertAlmostEqual(e["custom_data"]["value"], 45.90)
        self.assertEqual(e["user_data"]["ph"], [hashlib.sha256(b"5511987654321").hexdigest()])
        self.assertNotIn("98765", json.dumps(e))

    def test_simulacao_nao_acessa_rede(self):
        dados = self.tmp / "repo"
        (dados / "data/imports/entre-irmaos").mkdir(parents=True)
        shutil.copy(self.csv, dados / "data/imports/entre-irmaos/pedidos-confirmados.csv")
        with mock.patch.object(pgi, "ROOT", dados), \
                mock.patch.object(pgi.urllib.request, "urlopen", side_effect=AssertionError("rede")):
            self.assertEqual(pgi.main(["meta-conversoes", "--cliente", "entre-irmaos"]), 0)
            self.assertEqual(pgi.main(["pedidos-resumo", "--cliente", "entre-irmaos"]), 0)
        previa = json.loads((dados / "data/processed/entre-irmaos/meta-conversoes-previa.json").read_text(encoding="utf-8"))
        self.assertEqual(previa["modo"], "simulacao")
        self.assertNotIn("98765", json.dumps(previa))
        self.assertTrue((dados / "data/processed/entre-irmaos/pedidos-resumo.csv").exists())

    def test_envio_sem_credencial_falha_sem_rede(self):
        dados = self.tmp / "repo"
        (dados / "data/imports/entre-irmaos").mkdir(parents=True)
        shutil.copy(self.csv, dados / "data/imports/entre-irmaos/pedidos-confirmados.csv")
        env = {k: v for k, v in os.environ.items() if "_META_" not in k}
        with mock.patch.object(pgi, "ROOT", dados), mock.patch.dict(os.environ, env, clear=True), \
                mock.patch.object(pgi.urllib.request, "urlopen", side_effect=AssertionError("rede")):
            self.assertEqual(pgi.main(["meta-conversoes", "--cliente", "entre-irmaos", "--send"]), 2)

    def test_envio_usa_token_no_corpo(self):
        capturado = {}

        class Resp:
            def __enter__(self):
                return self

            def __exit__(self, *a):
                return False

            def read(self):
                return b'{"events_received": 1}'

        def fake(req, timeout):
            capturado["url"] = req.full_url
            capturado["body"] = json.loads(req.data)
            return Resp()

        with mock.patch.object(pgi.urllib.request, "urlopen", side_effect=fake):
            r = pgi.enviar_meta([{"event_name": "Purchase"}], "123", "TOKEN_DE_TESTE", "v26.0", "TEST1")
        self.assertEqual(r, [{"events_received": 1}])
        self.assertEqual(capturado["url"], "https://graph.facebook.com/v26.0/123/events")
        self.assertNotIn("TOKEN", capturado["url"])
        self.assertEqual(capturado["body"]["test_event_code"], "TEST1")

    def test_slug_invalido(self):
        for slug in ("../x", "_template", "Entre"):
            with self.assertRaises(pgi.ErroDeDados):
                pgi.validar_slug(slug)


if __name__ == "__main__":
    unittest.main()
