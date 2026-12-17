"""Funções compartilhadas pelos hooks do PGI.

Somente biblioteca padrão do Python 3.9+. Os hooks recebem o JSON do Claude Code
pela entrada padrão e respondem pela saída padrão (decisão) ou pelo código de saída.
"""
from __future__ import annotations

import json
import os
import re
import sys
from pathlib import Path
from typing import Any, Iterable

# ---------------------------------------------------------------------------
# Padrões de credenciais. Servem para bloquear gravação e para mascarar logs.
# ---------------------------------------------------------------------------
CREDENTIAL_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("token de acesso da Meta", re.compile(r"\bEAA[A-Za-z0-9]{30,}")),
    ("chave de API do Google", re.compile(r"\bAIza[0-9A-Za-z_\-]{35}")),
    ("token OAuth do Google", re.compile(r"\bya29\.[0-9A-Za-z_\-]{20,}")),
    ("refresh token do Google", re.compile(r"\b1//0[0-9A-Za-z_\-]{30,}")),
    ("chave secreta (sk-)", re.compile(r"\bsk-[A-Za-z0-9_\-]{20,}")),
    ("token do GitHub", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{30,}")),
    ("chave de acesso AWS", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("chave privada", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |)PRIVATE KEY-----")),
    ("token JWT", re.compile(r"\beyJ[A-Za-z0-9_\-]{10,}\.[A-Za-z0-9_\-]{10,}\.[A-Za-z0-9_\-]{10,}")),
    (
        "senha ou segredo atribuído",
        re.compile(
            r"(?i)\b(?:password|senha|secret|segredo|api[_-]?key|access[_-]?token|client[_-]?secret)"
            r"\s*[:=]\s*['\"]?(?!PENDENTE|<|\{|\[|\$\{|exemplo|xxx)[^\s'\"]{8,}"
        ),
    ),
]

# ---------------------------------------------------------------------------
# Domínios de APIs que executam ações reais (anúncios, mensagens, CRM).
# Proibidos na Fase 1 em qualquer ferramenta.
# ---------------------------------------------------------------------------
BLOCKED_API_DOMAINS: list[str] = [
    "graph.facebook.com",
    "graph.instagram.com",
    "graph.whatsapp.com",
    "business.facebook.com",
    "googleads.googleapis.com",
    "analyticsdata.googleapis.com",
    "analyticsadmin.googleapis.com",
    "tagmanager.googleapis.com",
    "api.hubapi.com",
    "api.pipedrive.com",
    "api.rd.services",
    "api.kommo.com",
    "amocrm.com",
]

# Comandos de rede no Bash. Bloqueados na Fase 1 (o WebFetch cobre consulta a documentação).
NETWORK_COMMANDS = re.compile(
    r"(?:^|[\s;&|(`])(?:curl|wget|nc|ncat|telnet|ssh|scp|sftp|rsync|ftp|http|httpie)\b"
)

# Bibliotecas de rede chamadas por linha de comando (python -c, node -e).
INLINE_NETWORK = re.compile(
    r"(?:python3?|node|ruby|perl)\s+-[ce]\s+.*(?:requests|urllib|http\.client|fetch\(|axios|socket)",
    re.S,
)

# Arquivos que só podem ser lidos ou editados por pessoas.
SECRET_FILE = re.compile(
    r"(?:^|/)(?:\.env(?:\..+)?|secrets/.*|.*credential.*|.*\.pem|.*\.key)$", re.I
)

# Diretório de cliente: clients/{slug}/...
CLIENT_PATH = re.compile(r"(?:^|/)clients/([a-z0-9][a-z0-9\-]*)(?:/|$)")
NON_CLIENT_DIRS = {"_template"}


def project_dir() -> Path:
    return Path(os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd()).resolve()


def read_event() -> dict[str, Any]:
    raw = sys.stdin.read()
    if not raw.strip():
        return {}
    try:
        return json.loads(raw)
    except json.JSONDecodeError:
        return {}


def deny(reason: str) -> None:
    """Bloqueia a chamada de ferramenta e explica o motivo ao Claude."""
    print(
        json.dumps(
            {
                "hookSpecificOutput": {
                    "hookEventName": "PreToolUse",
                    "permissionDecision": "deny",
                    "permissionDecisionReason": f"[PGI] {reason}",
                }
            },
            ensure_ascii=False,
        )
    )
    sys.exit(0)


def allow_silently() -> None:
    sys.exit(0)


def iter_strings(value: Any) -> Iterable[str]:
    """Percorre todos os textos dentro do tool_input (inclui MultiEdit e MCP)."""
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for v in value.values():
            yield from iter_strings(v)
    elif isinstance(value, list):
        for v in value:
            yield from iter_strings(v)


def find_credential(text: str) -> str | None:
    for label, pattern in CREDENTIAL_PATTERNS:
        if pattern.search(text):
            return label
    return None


def redact(text: str) -> str:
    for _, pattern in CREDENTIAL_PATTERNS:
        text = pattern.sub("[REDACTED]", text)
    return text


def relative_path(path_str: str) -> str:
    """Caminho relativo ao projeto, com barras normais. Fora do projeto: caminho absoluto."""
    if not path_str:
        return ""
    p = Path(path_str)
    if not p.is_absolute():
        p = project_dir() / p
    try:
        return p.resolve().relative_to(project_dir()).as_posix()
    except ValueError:
        return p.as_posix()


def target_paths(tool_name: str, tool_input: dict[str, Any]) -> list[str]:
    """Arquivos que a ferramenta lê ou altera."""
    paths: list[str] = []
    for key in ("file_path", "notebook_path", "path"):
        if isinstance(tool_input.get(key), str):
            paths.append(tool_input[key])
    if tool_name == "Bash":
        cmd = tool_input.get("command", "")
        paths.extend(m.group(0) for m in re.finditer(r"[\w./\-]*clients/[a-z0-9][a-z0-9\-]*[\w./\-]*", cmd))
    return [relative_path(p) for p in paths]


def clients_in(paths: Iterable[str]) -> set[str]:
    found: set[str] = set()
    for p in paths:
        m = CLIENT_PATH.search(p)
        if m and m.group(1) not in NON_CLIENT_DIRS:
            found.add(m.group(1))
    return found


# ---------------------------------------------------------------------------
# Conectores MCP das plataformas (ADR 0005). Política em integrations-policy.json.
# ---------------------------------------------------------------------------
def load_integrations_policy() -> dict[str, Any]:
    path = Path(__file__).resolve().parent / "integrations-policy.json"
    try:
        return json.loads(path.read_text(encoding="utf-8")).get("servidores", {})
    except (OSError, json.JSONDecodeError, AttributeError):
        return {}


def split_mcp_name(tool_name: str) -> tuple[str, str] | None:
    """mcp__servidor__ferramenta -> (servidor, ferramenta)."""
    if not tool_name.startswith("mcp__"):
        return None
    parts = tool_name.split("__", 2)
    if len(parts) != 3 or not parts[1] or not parts[2]:
        return None
    return parts[1], parts[2]


def mcp_integration(tool_name: str) -> tuple[str, bool] | None:
    """Se a ferramenta é de um conector da política, devolve (servidor, é_leitura).

    Fail-closed: ferramenta de servidor conhecido que não bate com nenhum padrão de leitura
    é tratada como escrita.
    """
    split = split_mcp_name(tool_name)
    if split is None:
        return None
    server, tool = split
    policy = load_integrations_policy().get(server)
    if not isinstance(policy, dict):
        return None
    patterns = policy.get("leitura") or []
    is_read = any(re.search(p, tool) for p in patterns if isinstance(p, str))
    return server, is_read


def state_dir() -> Path:
    d = project_dir() / "logs" / ".session-state"
    d.mkdir(parents=True, exist_ok=True)
    return d


def safe_session_id(event: dict[str, Any]) -> str:
    sid = str(event.get("session_id") or "sem-sessao")
    return re.sub(r"[^A-Za-z0-9_\-]", "_", sid)[:80]
