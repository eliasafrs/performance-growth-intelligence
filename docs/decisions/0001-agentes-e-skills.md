# ADR 0001 — Agentes para papéis, Skills para processos

- **Status:** aceito · **Data:** 2026-12-12 · **Decidido por:** Eliasaf

## Contexto
A especificação pede especialistas independentes, cada um com instruções, conhecimentos, processos e entregáveis. O Claude Code oferece dois mecanismos: subagentes (`.claude/agents/`), com contexto, ferramentas e modelo próprios, e Skills (`.claude/skills/`), com processos reutilizáveis.

Uma versão anterior (v0.1.0, rascunho) usava só Skills, em pastas por categoria com script de publicação.

## Decisão
- Agentes representam papéis (quem atua) e definem identidade, limites e ferramentas.
- Skills representam processos (como se faz) e seguem o template de 14 seções.
- Agentes pré-carregam suas Skills pelo campo `skills`.
- Skills ficam planas em `.claude/skills/{nome}/`, como o Claude Code descobre. A ideia de categorias com script foi abandonada.

## Consequências
- Um processo pode servir a vários papéis sem duplicação.
- Ferramentas ficam restritas por papel (ex.: auditor só lê).
- A categoria de uma Skill vai em `metadata.layer`, não na pasta (confirmado no ADR 0004).
