"""Testes do quadro completo de especialistas (ADR 0008). Somente biblioteca padrão."""
from __future__ import annotations

import re
import unittest
from pathlib import Path

from test_phase1 import frontmatter

ROOT = Path(__file__).resolve().parent.parent
AGENTS = ROOT / ".claude/agents"
SKILLS = ROOT / ".claude/skills"
NEW = {
    "tracking-specialist": "tracking-implementation",
    "creative-specialist": "creative-strategy",
    "copywriting-specialist": "performance-copywriting",
    "cro-specialist": "landing-page-optimization",
    "competitor-specialist": "competitor-research",
    "lead-management-specialist": "lead-management",
    "sales-specialist": "sales-conversion",
    "crm-specialist": "crm-management",
    "analytics-specialist": "performance-analysis",
    "financial-specialist": "financial-analysis",
    "growth-specialist": "growth-experiments",
    "hamburgueria-specialist": "niche-hamburgueria",
    "isp-specialist": "niche-isp",
}


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class EspecialistasTest(unittest.TestCase):
    def test_cada_agente_carrega_sua_skill(self):
        for agent, skill in NEW.items():
            with self.subTest(agent=agent):
                self.assertTrue((SKILLS / skill / "SKILL.md").is_file())
                self.assertIn(skill, frontmatter(AGENTS / f"{agent}.md")["skills"])
                self.assertIn(f"`{agent}`", read(SKILLS / skill / "SKILL.md"))

    def test_especialistas_nao_escrevem_nem_executam(self):
        for agent in NEW:
            with self.subTest(agent=agent):
                fm = frontmatter(AGENTS / f"{agent}.md")
                proibidas = {"Write", "Edit", "Bash", "Agent"}
                self.assertFalse({t.strip() for t in fm["tools"].split(",")} & proibidas)
                self.assertEqual({t.strip() for t in fm["disallowedTools"].split(",")}, proibidas)

    def test_orquestrador_roteia_todos(self):
        text = read(AGENTS / "growth-orchestrator.md")
        for path in AGENTS.glob("*.md"):
            if path.stem != "growth-orchestrator":
                self.assertRegex(text, rf"`{path.stem}` \| Sim", path.stem)

    def test_toda_skill_tem_quem_use(self):
        usadas = {s for p in AGENTS.glob("*.md") for s in frontmatter(p).get("skills", [])}
        todas = {p.parent.name for p in SKILLS.glob("*/SKILL.md")}
        # niche-builder é lida pelo orquestrador só quando chega um segmento novo.
        self.assertEqual(todas - usadas, {"niche-builder"})
        self.assertIn("skills/niche-builder/SKILL.md", read(AGENTS / "growth-orchestrator.md"))

    def test_nenhuma_referencia_quebrada(self):
        """Agente ou Skill citado com seta ou sufixo -specialist precisa existir."""
        nomes = {p.stem for p in AGENTS.glob("*.md")} | {p.parent.name for p in SKILLS.glob("*/SKILL.md")}
        for path in [*AGENTS.glob("*.md"), *SKILLS.glob("*/SKILL.md")]:
            text = read(path)
            citados = set(re.findall(r"`([a-z]+(?:-[a-z]+)*-specialist)`", text))
            for trecho in re.findall(r"→ ([^|\n]+)", text):
                citados |= set(re.findall(r"`([a-z]+(?:-[a-z]+)+)`", trecho))
            with self.subTest(arquivo=str(path.relative_to(ROOT))):
                self.assertEqual(citados - nomes, set())
                self.assertNotRegex(text, r"\(Fase [2-5]\)")

    def test_skills_novas_tem_referencias_datadas(self):
        for skill in [*NEW.values(), "niche-builder"]:
            with self.subTest(skill=skill):
                refs = read(SKILLS / skill / "SKILL.md").split("## 14.")[1]
                self.assertRegex(refs, r"20\d\d-\d\d-\d\d")

    def test_nicho_e_skill_nao_citam_cliente(self):
        arquivos = [*(ROOT / "niches/isp").glob("*.md"),
                    *[SKILLS / s / "SKILL.md" for s in [*NEW.values(), "niche-builder"]]]
        for path in arquivos:
            text = read(path).lower()
            for termo in ("entre irmãos", "entre-irmaos", "vila itaim"):
                self.assertNotIn(termo, text, f"{path.name} cita o cliente")


class NichoProvedorTest(unittest.TestCase):
    DIR = ROOT / "niches/isp"

    def test_arquivos(self):
        for name in ("NICHE.md", "audience.md", "offers.md", "acquisition.md", "sales-funnel.md",
                     "followup.md", "kpis.md", "geographic-strategy.md"):
            self.assertTrue((self.DIR / name).is_file(), name)

    def test_doze_situacoes_com_mensagem(self):
        situacoes, mensagens = read(self.DIR / "followup.md").split("## Mensagens de referência")
        self.assertEqual(len(re.findall(r"^\| \d+ \|", situacoes, re.M)), 12)
        self.assertEqual(len(re.findall(r"^\d+\. \*\*", mensagens, re.M)), 12)

    def test_sem_benchmark_sem_fonte(self):
        self.assertNotRegex(read(self.DIR / "kpis.md").split("## Benchmarks documentados")[1], r"\d+\s?%")


if __name__ == "__main__":
    unittest.main(verbosity=2)
