"""Testes da Fase 1 do PGI. Somente biblioteca padrão.

Executar: ./tests/run-phase1.sh  (ou python3 -m unittest discover -s tests -v)
"""
from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HOOKS = ROOT / ".claude" / "hooks"
sys.path.insert(0, str(HOOKS))
import _pgi_common as common  # noqa: E402

NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
SKILL_SECTIONS = [
    "Nome e descrição", "Objetivo", "Especialização", "Conhecimentos obrigatórios",
    "Quando deve ser acionada", "Quando não deve ser acionada", "Dados de entrada necessários",
    "Processo de trabalho", "Critérios de análise", "Indicadores", "Formato dos entregáveis",
    "Regras de segurança", "Critérios de qualidade", "Referências técnicas atualizadas",
]
AGENT_SECTIONS = [
    "Identidade", "Objetivo", "Responsabilidades", "Limites de atuação",
    "Critérios de acionamento", "Ferramentas permitidas", "Regras de segurança", "Formato de entrega",
]


def frontmatter(path: Path) -> dict:
    """Parser mínimo de frontmatter YAML (chaves de topo, blocos >- e listas)."""
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return {}
    data: dict = {}
    key = None
    for line in m.group(1).splitlines():
        if re.match(r"^[A-Za-z_][\w-]*:", line):
            key, _, value = line.partition(":")
            key, value = key.strip(), value.strip()
            data[key] = [] if value == "" else ("" if value in (">-", "|", ">") else value)
        elif key is not None and line.strip().startswith("- ") and isinstance(data[key], list):
            data[key].append(line.strip()[2:].strip())
        elif key is not None and isinstance(data.get(key), str):
            data[key] = (data[key] + " " + line.strip()).strip()
        elif key is not None and data.get(key) == [] and line.startswith("  "):
            data[key] = {}  # mapa aninhado (ex.: metadata)
    return data


def headings(path: Path) -> list[str]:
    return re.findall(r"^## \d+\. (.+)$", path.read_text(encoding="utf-8"), re.M)


class EstruturaTest(unittest.TestCase):
    REQUIRED = [
        "CLAUDE.md", "README.md", "ROADMAP.md", "CHANGELOG.md", "VERSION", ".gitignore",
        ".claude/settings.json",
        ".claude/agents/growth-orchestrator.md", ".claude/agents/quality-auditor.md",
        ".claude/skills/client-onboarding/SKILL.md", ".claude/skills/growth-diagnosis/SKILL.md",
        ".claude/rules/security.md", ".claude/rules/approval-policy.md",
        ".claude/rules/data-integrity.md", ".claude/rules/client-isolation.md",
        ".claude/rules/marketing-standards.md",
        ".claude/hooks/pre-execution-check", ".claude/hooks/approval-validator",
        ".claude/hooks/audit-logger", ".claude/hooks/_pgi_common.py",
        ".claude/hooks/execution-policy.json",
        "templates/skill-template.md", "templates/agent.md", "templates/specialist-delivery.md", "templates/campaign-brief.md",
        "templates/creative-brief.md", "templates/session-briefing.md",
        "templates/weekly-report.md", "templates/monthly-report.md",
        "templates/lead-followup.md", "templates/strategic-plan.md", "templates/audit-report.md",
        "niches/_template/NICHE.md", "niches/_template/audience.md",
        "niches/_template/acquisition.md", "niches/_template/sales-funnel.md",
        "niches/_template/followup.md", "niches/_template/kpis.md",
        "clients/_template/PROFILE.md", "clients/_template/BUSINESS.md",
        "clients/_template/MARKETING.md", "clients/_template/SALES.md",
        "clients/_template/TRACKING.md", "clients/_template/GOALS.md",
        "clients/_template/history/approvals/_modelo-aprovacao.md",
        "docs/architecture/overview.md", "docs/architecture/protocolo-de-entrega.md",
        "docs/decisions/0001-agentes-e-skills.md", "docs/decisions/0004-definicoes-da-v1.md",
    ]

    def test_arquivos_obrigatorios(self):
        missing = [p for p in self.REQUIRED if not (ROOT / p).is_file()]
        self.assertEqual(missing, [], f"Faltam: {missing}")

    def test_versao_semantica(self):
        self.assertRegex((ROOT / "VERSION").read_text().strip(), r"^\d+\.\d+\.\d+$")

    def test_versao_no_changelog(self):
        version = (ROOT / "VERSION").read_text().strip()
        self.assertIn(f"[{version}]", (ROOT / "CHANGELOG.md").read_text(encoding="utf-8"))

    def test_hooks_executaveis(self):
        if os.name == "nt":
            self.skipTest("bit de execução não se aplica no Windows")
        for name in ("pre-execution-check", "approval-validator", "audit-logger"):
            self.assertTrue(os.access(HOOKS / name, os.X_OK), name)

    def test_sem_templates_dentro_de_claude(self):
        names = [p.name for p in (ROOT / ".claude" / "skills").iterdir()]
        self.assertFalse([n for n in names if n.startswith("_")], "Templates não podem ficar em .claude/skills")


class ConfiguracaoTest(unittest.TestCase):
    def setUp(self):
        self.settings = json.loads((ROOT / ".claude/settings.json").read_text(encoding="utf-8"))

    def test_agente_principal_existe(self):
        agent = self.settings.get("agent")
        self.assertTrue((ROOT / ".claude/agents" / f"{agent}.md").is_file())

    def test_negacoes_essenciais(self):
        deny = self.settings["permissions"]["deny"]
        for rule in ("Read(./.env)", "Bash(curl *)", "WebFetch(domain:graph.facebook.com)",
                     "WebFetch(domain:googleads.googleapis.com)", "Edit(./.claude/settings.json)",
                     "Edit(./.claude/hooks/**)"):
            self.assertIn(rule, deny)

    def test_ask_nao_anula_allow_de_bash(self):
        self.assertNotIn("Bash", self.settings["permissions"].get("ask", []))

    def test_hooks_registrados_existem(self):
        for event in ("PreToolUse", "PostToolUse"):
            for group in self.settings["hooks"][event]:
                for hook in group["hooks"]:
                    script = re.search(r"\.claude/hooks/([\w\-]+)", hook["command"]).group(1)
                    self.assertTrue((HOOKS / script).is_file(), script)

    def test_execucao_desligada_na_fase_1(self):
        policy = json.loads((HOOKS / "execution-policy.json").read_text(encoding="utf-8"))
        self.assertFalse(policy["execution_enabled"])


class AgentesSkillsTest(unittest.TestCase):
    def test_skills(self):
        skills = sorted((ROOT / ".claude/skills").glob("*/SKILL.md"))
        self.assertTrue(skills)
        for path in skills:
            with self.subTest(skill=path.parent.name):
                fm = frontmatter(path)
                self.assertEqual(fm.get("name"), path.parent.name)
                self.assertRegex(fm["name"], NAME_RE)
                self.assertLessEqual(len(fm["name"]), 64)
                self.assertTrue(fm.get("description"))
                self.assertLessEqual(len(fm["description"]), 1024)
                self.assertIn("Use quando", fm["description"])
                self.assertEqual(headings(path), SKILL_SECTIONS)

    def test_agentes(self):
        skill_names = {p.parent.name for p in (ROOT / ".claude/skills").glob("*/SKILL.md")}
        for path in sorted((ROOT / ".claude/agents").glob("*.md")):
            with self.subTest(agent=path.stem):
                fm = frontmatter(path)
                self.assertEqual(fm.get("name"), path.stem)
                self.assertRegex(fm["name"], NAME_RE)
                self.assertTrue(fm.get("description"))
                self.assertEqual(headings(path), AGENT_SECTIONS)
                for s in fm.get("skills", []) or []:
                    self.assertIn(s, skill_names, f"Skill {s} citada pelo agente não existe")

    def test_auditor_somente_leitura(self):
        fm = frontmatter(ROOT / ".claude/agents/quality-auditor.md")
        tools = {t.strip() for t in fm["tools"].split(",")}
        self.assertTrue(tools <= {"Read", "Grep", "Glob"}, tools)

    def test_skills_tem_categoria(self):
        layers = {"orchestration", "acquisition", "commercial", "intelligence", "niche"}
        for path in sorted((ROOT / ".claude/skills").glob("*/SKILL.md")):
            with self.subTest(skill=path.parent.name):
                m = re.search(r"^  layer:\s*(\S+)", path.read_text(encoding="utf-8"), re.M)
                self.assertTrue(m and m.group(1) in layers, "metadata.layer ausente ou inválido")

    def test_protocolo_de_entrega_tem_os_nove_campos(self):
        campos = ["Contexto", "Diagnóstico", "Dados utilizados", "Recomendações", "Justificativas",
                  "Hipóteses", "Riscos", "Indicadores", "Próxima ação"]
        for path in (ROOT / "templates/specialist-delivery.md", ROOT / "docs/architecture/protocolo-de-entrega.md"):
            text = path.read_text(encoding="utf-8")
            for i, campo in enumerate(campos, 1):
                self.assertIn(f"## {i}. {campo}", text, f"{campo} em {path.name}")

    def test_templates_tem_secoes(self):
        self.assertEqual(headings(ROOT / "templates/skill-template.md"), SKILL_SECTIONS)
        self.assertEqual(headings(ROOT / "templates/agent.md"), AGENT_SECTIONS)


class HooksTest(unittest.TestCase):
    """Executa os hooks como o Claude Code faz: JSON na entrada padrão."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        (self.tmp / "clients").mkdir()
        self.env = dict(os.environ, CLAUDE_PROJECT_DIR=str(self.tmp))

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def run_hook(self, name, tool_name, tool_input, session="s1"):
        event = {"session_id": session, "hook_event_name": "PreToolUse",
                 "tool_name": tool_name, "tool_input": tool_input}
        proc = subprocess.run([sys.executable, str(HOOKS / name)], input=json.dumps(event),
                              capture_output=True, text=True, env=self.env, timeout=20)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        if not proc.stdout.strip():
            return None
        return json.loads(proc.stdout)["hookSpecificOutput"]["permissionDecision"]

    def pre(self, *a, **k):
        return self.run_hook("pre-execution-check", *a, **k)

    # --- devem bloquear ---------------------------------------------------
    def test_bloqueia_curl_para_api_da_meta(self):
        self.assertEqual(self.pre("Bash", {"command": "curl -s https://graph.facebook.com/v21.0/act_1/campaigns"}), "deny")

    def test_bloqueia_qualquer_curl(self):
        self.assertEqual(self.pre("Bash", {"command": "curl https://example.com"}), "deny")

    def test_bloqueia_rede_inline(self):
        self.assertEqual(self.pre("Bash", {"command": "python3 -c 'import requests; requests.get(\"x\")'"}), "deny")

    def test_bloqueia_webfetch_google_ads_api(self):
        self.assertEqual(self.pre("WebFetch", {"url": "https://googleads.googleapis.com/v18/customers", "prompt": "x"}), "deny")

    def test_bloqueia_mcp_de_anuncios(self):
        self.assertEqual(self.pre("mcp__meta-ads__get_campaigns", {}), "deny")

    def test_bloqueia_token_meta_em_arquivo(self):
        token = "EAAB" + "x" * 40
        self.assertEqual(self.pre("Write", {"file_path": str(self.tmp / "clients/a/x.md"), "content": f"token {token}"}), "deny")

    def test_bloqueia_chave_google_em_edicao(self):
        key = "AIza" + "B" * 35
        self.assertEqual(self.pre("Edit", {"file_path": str(self.tmp / "r.md"), "old_string": "a", "new_string": key}), "deny")

    def test_bloqueia_senha_atribuida(self):
        self.assertEqual(self.pre("Write", {"file_path": str(self.tmp / "r.md"), "content": "senha: Sup3rS3cret!"}), "deny")

    def test_bloqueia_leitura_de_env(self):
        self.assertEqual(self.pre("Read", {"file_path": str(self.tmp / ".env")}), "deny")

    def test_bloqueia_cat_de_env(self):
        self.assertEqual(self.pre("Bash", {"command": "cat .env"}), "deny")

    def test_bloqueia_segundo_cliente_na_sessao(self):
        self.assertIsNone(self.pre("Read", {"file_path": str(self.tmp / "clients/entre-irmaos/PROFILE.md")}))
        self.assertEqual(self.pre("Read", {"file_path": str(self.tmp / "clients/isp-pilot/PROFILE.md")}), "deny")

    def test_bloqueia_dois_clientes_no_mesmo_comando(self):
        self.assertEqual(self.pre("Bash", {"command": "diff clients/a/GOALS.md clients/b/GOALS.md"}), "deny")

    def test_bloqueia_execucao_na_fase_1(self):
        self.assertEqual(self.run_hook("approval-validator", "Bash", {"command": "python3 integrations/meta/pause_campaign.py --execute"}), "deny")

    def test_bloqueia_mcp_de_escrita(self):
        self.assertEqual(self.run_hook("approval-validator", "mcp__crm__update_deal", {}), "deny")

    # --- devem passar -----------------------------------------------------
    def test_permite_comando_local(self):
        self.assertIsNone(self.pre("Bash", {"command": "git status"}))

    def test_permite_documentacao_oficial(self):
        self.assertIsNone(self.pre("WebFetch", {"url": "https://developers.facebook.com/docs/marketing-api", "prompt": "x"}))

    def test_permite_documento_que_cita_dominio(self):
        self.assertIsNone(self.pre("Write", {"file_path": str(self.tmp / "k.md"), "content": "A API fica em graph.facebook.com"}))

    def test_permite_template_com_pendente(self):
        self.assertIsNone(self.pre("Write", {"file_path": str(self.tmp / "clients/_template/x.md"), "content": "senha: PENDENTE"}))

    def test_permite_mesmo_cliente_e_template(self):
        self.assertIsNone(self.pre("Read", {"file_path": str(self.tmp / "clients/a/PROFILE.md")}))
        self.assertIsNone(self.pre("Read", {"file_path": str(self.tmp / "clients/_template/PROFILE.md")}))
        self.assertIsNone(self.pre("Write", {"file_path": str(self.tmp / "clients/a/GOALS.md"), "content": "meta"}))

    def test_sessoes_diferentes_clientes_diferentes(self):
        self.assertIsNone(self.pre("Read", {"file_path": str(self.tmp / "clients/a/x.md")}, session="s1"))
        self.assertIsNone(self.pre("Read", {"file_path": str(self.tmp / "clients/b/x.md")}, session="s2"))

    def test_validator_ignora_leitura(self):
        self.assertIsNone(self.run_hook("approval-validator", "Read", {"file_path": "README.md"}))

    def test_execucao_com_aprovacao_quando_ligada(self):
        hooks_copy = self.tmp / "hooks"
        shutil.copytree(HOOKS, hooks_copy)
        (hooks_copy / "execution-policy.json").write_text('{"execution_enabled": true}')
        approvals = self.tmp / "clients/a/history/approvals"
        approvals.mkdir(parents=True)
        cmd = "python3 integrations/meta/pause_campaign.py --execute --id 9"

        def run():
            event = {"session_id": "s", "tool_name": "Bash", "tool_input": {"command": cmd}}
            p = subprocess.run([sys.executable, str(hooks_copy / "approval-validator")], input=json.dumps(event),
                               capture_output=True, text=True, env=self.env, timeout=20)
            return json.loads(p.stdout)["hookSpecificOutput"]["permissionDecision"] if p.stdout.strip() else None

        self.assertEqual(run(), "deny")  # sem aprovação
        (approvals / "APR-1.md").write_text(
            "---\nstatus: pendente\nacao: \"pause_campaign.py --execute --id 9\"\naprovado_por: X\nvalido_ate: 2999-01-01\n---\n")
        self.assertEqual(run(), "deny")  # pendente
        (approvals / "APR-1.md").write_text(
            "---\nstatus: aprovado\nacao: \"pause_campaign.py --execute --id 9\"\naprovado_por: X\nvalido_ate: 2000-01-01\n---\n")
        self.assertEqual(run(), "deny")  # expirada
        (approvals / "APR-1.md").write_text(
            "---\nstatus: aprovado\nacao: \"pause_campaign.py --execute --id 9\"\naprovado_por: X\nvalido_ate: 2999-01-01\n---\n")
        self.assertIsNone(run())  # válida

    def test_audit_logger_registra_sem_segredo(self):
        token = "EAAB" + "y" * 40
        event = {"session_id": "s9", "tool_name": "Bash", "tool_input": {"command": f"echo {token}"}}
        p = subprocess.run([sys.executable, str(HOOKS / "audit-logger")], input=json.dumps(event),
                           capture_output=True, text=True, env=self.env, timeout=20)
        self.assertEqual(p.returncode, 0)
        line = (self.tmp / "logs/audit.jsonl").read_text(encoding="utf-8").strip().splitlines()[-1]
        record = json.loads(line)
        self.assertEqual(record["tool"], "Bash")
        self.assertNotIn(token, line)
        self.assertIn("[REDACTED]", record["target"])

    def test_audit_logger_nao_falha_com_entrada_vazia(self):
        p = subprocess.run([sys.executable, str(HOOKS / "audit-logger")], input="",
                           capture_output=True, text=True, env=self.env, timeout=20)
        self.assertEqual(p.returncode, 0)


class ProtecaoDeDadosTest(unittest.TestCase):
    def tracked_files(self):
        try:
            out = subprocess.run(["git", "ls-files", "--cached", "--others", "--exclude-standard"],
                                 cwd=ROOT, capture_output=True, text=True, check=True).stdout
            return [ROOT / f for f in out.splitlines() if f]
        except (OSError, subprocess.CalledProcessError):
            return [p for p in ROOT.rglob("*") if p.is_file() and ".git" not in p.parts]

    def test_nenhuma_credencial_versionada(self):
        found = []
        for f in self.tracked_files():
            if f.name == "test_phase1.py" or f.suffix in {".png", ".jpg", ".pdf"}:
                continue
            try:
                label = common.find_credential(f.read_text(encoding="utf-8"))
            except (UnicodeDecodeError, OSError):
                continue
            if label:
                found.append(f"{f.relative_to(ROOT)}: {label}")
        self.assertEqual(found, [])

    def test_gitignore_protege(self):
        gi = (ROOT / ".gitignore").read_text(encoding="utf-8")
        for pattern in (".env", "logs/*", "data/imports/*", "data/processed/*", ".claude/settings.local.json"):
            self.assertIn(pattern, gi)

    def test_nenhum_cliente_real_com_dados_pessoais(self):
        phone = re.compile(r"\(?\b\d{2}\)?\s?9\d{4}-?\d{4}\b")
        email = re.compile(r"\b[\w.+-]+@[\w-]+\.[\w.]+\b")
        for f in (ROOT / "clients").rglob("*.md"):
            text = f.read_text(encoding="utf-8")
            self.assertIsNone(phone.search(text), f"Telefone em {f}")
            self.assertIsNone(email.search(text), f"E-mail em {f}")


class GitTest(unittest.TestCase):
    def test_repositorio_git(self):
        r = subprocess.run(["git", "rev-parse", "--is-inside-work-tree"], cwd=ROOT, capture_output=True, text=True)
        if r.returncode != 0:
            self.skipTest("fora de um repositório Git")
        self.assertEqual(r.stdout.strip(), "true")

    def test_logs_e_dados_ignorados(self):
        r = subprocess.run(["git", "check-ignore", "logs/audit.jsonl", "data/imports/x.csv", ".env"],
                           cwd=ROOT, capture_output=True, text=True)
        if r.returncode == 128:
            self.skipTest("fora de um repositório Git")
        self.assertEqual(len(r.stdout.split()), 3, r.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=2)
