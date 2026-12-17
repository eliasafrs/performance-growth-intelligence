#!/usr/bin/env bash
# Testes da Fase 1 do PGI. Uso: ./tests/run-phase1.sh
set -euo pipefail
cd "$(dirname "$0")/.."
PY="${PYTHON:-python3}"
"$PY" -m json.tool .claude/settings.json > /dev/null
"$PY" -m json.tool .claude/hooks/execution-policy.json > /dev/null
"$PY" -m json.tool .claude/hooks/integrations-policy.json > /dev/null
"$PY" -m json.tool .mcp.json > /dev/null
"$PY" -m unittest discover -s tests -p 'test_*.py' -v
