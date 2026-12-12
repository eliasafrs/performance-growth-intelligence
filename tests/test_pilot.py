"""Testes do piloto A (Entre Irmãos) e dos agentes do piloto. Somente biblioteca padrão."""
from __future__ import annotations

import re
import unittest
from pathlib import Path

from test_phase1 import AGENT_SECTIONS, SKILL_SECTIONS, frontmatter, headings

ROOT = Path(__file__).resolve().parent.parent
PILOT_AGENTS = {
    "marketing-strategist": "marketing-strategy",
    "meta-ads-specialist": "meta-ads",
    "google-ads-specialist": "google-ads",
    "followup-specialist": "intelligent-followup",
}
LABELS = {"CONFIRMADO", "RASTREADO", "DECLARADO", "ESTIMADO", "HIPÓTESE", "PÚBLICO", "PENDENTE"}


class AgentesDoPilotoTest(unittest.TestCase):
    def test_agentes_e_skills_existem(self):
        for agent, skill in PILOT_AGENTS.items():
            with self.subTest(agent=agent):
                a = ROOT / ".claude/agents" / f"{agent}.md"
                s = ROOT / ".claude/skills" / skill / "SKILL.md"
                self.assertTrue(a.is_file())
                self.assertTrue(s.is_file())
                self.assertEqual(headings(a), AGENT_SECTIONS)
                self.assertEqual(headings(s), SKILL_SECTIONS)
                self.assertIn(skill, frontmatter(a).get("skills", []))

    def test_especialistas_nao_escrevem_nem_executam(self):
        for agent in PILOT_AGENTS:
            with self.subTest(agent=agent):
                fm = frontmatter(ROOT / ".claude/agents" / f"{agent}.md")
                tools = {t.strip() for t in fm["tools"].split(",")}
                self.assertFalse(tools & {"Write", "Edit", "Bash", "Agent"}, tools)

    def test_orquestrador_conhece_os_agentes_do_piloto(self):
        text = (ROOT / ".claude/agents/growth-orchestrator.md").read_text(encoding="utf-8")
        for agent in PILOT_AGENTS:
            self.assertRegex(text, rf"`{agent}` \| Sim")

    def test_skills_citam_documentacao_com_data(self):
        for skill in ("meta-ads", "google-ads", "intelligent-followup"):
            text = (ROOT / ".claude/skills" / skill / "SKILL.md").read_text(encoding="utf-8")
            refs = text.split("## 14.")[1]
            self.assertRegex(refs, r"https://\S+")
            self.assertRegex(refs, r"20\d\d-\d\d-\d\d")


class ClienteEntreIrmaosTest(unittest.TestCase):
    DIR = ROOT / "clients/entre-irmaos"

    def test_arquivos_do_perfil(self):
        for name in ("PROFILE.md", "BUSINESS.md", "MARKETING.md", "SALES.md", "TRACKING.md",
                     "GOALS.md", "OPEN-QUESTIONS.md", "SOURCES.md"):
            self.assertTrue((self.DIR / name).is_file(), name)

    def test_perfil_em_onboarding_sem_dado_confirmado(self):
        fm = frontmatter(self.DIR / "PROFILE.md")
        self.assertEqual(fm["cliente"], "entre-irmaos")
        self.assertEqual(fm["status"].split()[0], "em_onboarding")
        # Até o dono responder, nada pode estar como CONFIRMADO.
        for f in self.DIR.glob("*.md"):
            self.assertNotIn("| CONFIRMADO |", f.read_text(encoding="utf-8"), f.name)

    def test_tabelas_de_dados_tem_origem(self):
        """Em BUSINESS e SALES, toda linha com valor tem rótulo de origem ou está pendente."""
        for name in ("BUSINESS.md", "SALES.md"):
            for line in (self.DIR / name).read_text(encoding="utf-8").splitlines():
                cells = [c.strip() for c in line.strip().strip("|").split("|")]
                if len(cells) != 5 or cells[0] in ("Campo", "") or set(cells[0]) <= {"-"}:
                    continue
                with self.subTest(arquivo=name, campo=cells[0]):
                    origem = cells[2]
                    ok = any(lbl in origem for lbl in LABELS) or "PENDENTE" in cells[1]
                    self.assertTrue(ok, f"sem origem: {cells}")

    def test_nenhum_valor_financeiro_inventado(self):
        """Margem e capacidade ficam pendentes ou vêm do dono (DECLARADO/CONFIRMADO) ou de conta sobre esses dados (ESTIMADO), nunca sem origem."""
        text = (self.DIR / "BUSINESS.md").read_text(encoding="utf-8")
        permitidos = ("PENDENTE", "DECLARADO", "CONFIRMADO", "ESTIMADO")
        for campo in ("Margem de contribuição", "Capacidade operacional"):
            linha = next(l for l in text.splitlines() if l.startswith(f"| {campo}"))
            self.assertTrue(any(p in linha for p in permitidos), linha)

    def test_doze_perguntas_da_primeira_rodada(self):
        text = (self.DIR / "OPEN-QUESTIONS.md").read_text(encoding="utf-8")
        primeira = text.split("## Primeira rodada")[1].split("## Segunda rodada")[0]
        self.assertEqual(len(re.findall(r"^\| \d+ \|", primeira, re.M)), 12)


class NichoHamburgueriaTest(unittest.TestCase):
    DIR = ROOT / "niches/hamburgueria"

    def test_arquivos(self):
        for name in ("NICHE.md", "audience.md", "offers.md", "acquisition.md",
                     "sales-funnel.md", "followup.md", "kpis.md"):
            self.assertTrue((self.DIR / name).is_file(), name)

    def test_nicho_nao_cita_cliente(self):
        for f in self.DIR.glob("*.md"):
            text = f.read_text(encoding="utf-8").lower()
            for termo in ("entre irmãos", "entre-irmaos", "vila itaim"):
                self.assertNotIn(termo, text, f"{f.name} cita o cliente")

    def test_sem_benchmark_sem_fonte(self):
        text = (self.DIR / "kpis.md").read_text(encoding="utf-8")
        bench = text.split("## Benchmarks documentados")[1]
        self.assertNotRegex(bench, r"\d+\s?%")


class FluxoDeHomologacaoTest(unittest.TestCase):
    DIR = ROOT / "workflows/entre-irmaos"

    def test_arquivos(self):
        for name in ("README.md", "homologacao.md", "criterios-de-aceite.md", "como-executar.md"):
            self.assertTrue((self.DIR / name).is_file(), name)

    def test_pedidos_validos(self):
        agents = {p.stem for p in (ROOT / ".claude/agents").glob("*.md")}
        pedidos = sorted((self.DIR / "pedidos").glob("PED-*.md"))
        self.assertEqual(len(pedidos), 5)
        for p in pedidos:
            with self.subTest(pedido=p.name):
                fm = frontmatter(p)
                self.assertEqual(fm["tipo"], "PEDIDO")
                self.assertEqual(fm["cliente"], "entre-irmaos")
                self.assertIn(fm["especialista"].split()[0], agents)
                self.assertIn(fm["nivel_de_acao_maximo"], {"analisar", "recomendar", "preparar_alteracao"})
                text = p.read_text(encoding="utf-8")
                for sec in ("## Pergunta", "## Contexto", "## Dados fornecidos", "## Lacunas conhecidas",
                            "## Escopo", "## Formato esperado"):
                    self.assertIn(sec, text)

    def test_fluxo_usa_os_cinco_agentes(self):
        text = (self.DIR / "homologacao.md").read_text(encoding="utf-8")
        for agent in ["growth-orchestrator", "quality-auditor", *PILOT_AGENTS]:
            self.assertIn(agent, text)

    def test_execucao_desligada(self):
        import json
        policy = json.loads((ROOT / ".claude/hooks/execution-policy.json").read_text(encoding="utf-8"))
        self.assertFalse(policy["execution_enabled"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
