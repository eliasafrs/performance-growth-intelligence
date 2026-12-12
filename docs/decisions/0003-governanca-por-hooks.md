# ADR 0003 — Governança garantida por permissões e hooks

- **Status:** aceito · **Data:** 2026-12-12

## Contexto
A especificação exige que nada seja executado sem aprovação, que clientes não se misturem e que credenciais não sejam gravadas. Instruções em `CLAUDE.md` e rules são seguidas pelo modelo, mas não garantidas.

## Decisão
- Regras em `.claude/rules/` explicam o porquê e orientam.
- Permissões em `.claude/settings.json` negam o que nunca deve acontecer (APIs de ação, arquivos de credenciais, edição da própria governança).
- Três hooks em Python 3, sem dependências:
  - `pre-execution-check`: rede, APIs, credenciais, isolamento de clientes.
  - `approval-validator`: ações de execução só com aprovação válida, e desligadas na Fase 1 (`execution-policy.json`).
  - `audit-logger`: registro de toda chamada em `logs/audit.jsonl`, sem conteúdo e com mascaramento.
- `.claude/settings.json` e `.claude/hooks/` só são editados por pessoas.

## Consequências
- Requer `python3` instalado.
- Bloqueios aparecem ao Claude com o motivo, para que ele explique ao usuário e siga outro caminho.
- Ligar a execução no futuro exige mudar `execution-policy.json` e registrar novo ADR.
