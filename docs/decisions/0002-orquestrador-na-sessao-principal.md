# ADR 0002 — Orquestrador como sessão principal

- **Status:** aceito · **Data:** 2026-12-12

## Contexto
O orquestrador precisa acionar especialistas. Ele pode ser um subagente chamado pela sessão ou a própria sessão.

## Decisão
`.claude/settings.json` define `"agent": "master-orchestrator"`. Toda sessão aberta no repositório já começa como orquestrador, com as restrições de ferramentas e as Skills dele, e aciona os especialistas como subagentes pela ferramenta Agent.

## Consequências
- O usuário conversa direto com o orquestrador, sem um passo extra.
- `claude --agent outro` sobrepõe a configuração quando for preciso trabalhar com um especialista diretamente.
- As ferramentas da sessão principal ficam limitadas às do orquestrador.
