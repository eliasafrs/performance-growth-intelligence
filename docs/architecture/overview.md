# Arquitetura do PGI

> Versão 0.1.0 · Fase 1 · Fontes oficiais consultadas em 2026-12-12: [diretório .claude](https://code.claude.com/docs/en/claude-directory), [subagentes](https://code.claude.com/docs/en/sub-agents), [hooks](https://code.claude.com/docs/en/hooks).

## Visão geral

```text
Usuário
  │
  ▼
growth-orchestrator  (sessão principal: "agent" em .claude/settings.json)
  │  skills pré-carregadas: client-onboarding, growth-diagnosis
  │
  ├── PEDIDO ──► especialista (subagente, .claude/agents/*.md)
  │               skills pré-carregadas pelo campo `skills`
  │◄── ENTREGA ──┘
  │
  ├── plano consolidado ──► quality-auditor (somente leitura) ──► AUDITORIA
  │
  ▼
Plano com aprovações pendentes  →  clients/{cliente}/history/
```

Cada chamada de ferramenta, de qualquer agente, passa por:

```text
PreToolUse:  pre-execution-check  →  approval-validator   (podem negar a chamada)
PostToolUse: audit-logger                                  (registra em logs/audit.jsonl)
```

## Camadas

| Camada | Peças | Natureza |
|---|---|---|
| Instrução | `CLAUDE.md`, `.claude/rules/` | Orientação carregada em toda sessão. O modelo segue, mas não é garantido. |
| Papéis | `.claude/agents/` | Quem atua: identidade, limites, ferramentas. |
| Processos | `.claude/skills/` | Como se faz: passo a passo, critérios, formato. |
| Garantias | `.claude/settings.json` (permissões), `.claude/hooks/` | Aplicadas pelo Claude Code independentemente do modelo. |
| Conhecimento | `niches/`, `knowledge/` (quando necessário) | Referência por segmento e por disciplina, com fontes. |
| Dados de cliente | `clients/{cliente}/`, `data/` | Um diretório por cliente; dados pessoais fora do Git. |
| Padrões | `templates/`, `docs/architecture/protocolo-de-entrega.md` | Formatos comuns entre agentes. |

## Agentes × Skills

O agente define **quem** (perspectiva, limites, ferramentas). A Skill define **como** (processo reproduzível). Um agente lista no campo `skills` as Skills que usa; o Claude Code injeta o conteúdo delas no contexto do agente ao iniciar. Uma Skill pode servir a vários agentes (ex.: `growth-diagnosis`, que o orquestrador carrega e outros agentes citam).

## Fluxo de uma sessão

1. A sessão abre como `growth-orchestrator`.
2. Cliente identificado → `clients/{cliente}/`. O hook vincula a sessão a esse cliente.
3. Sem perfil → `client-onboarding`. Com perfil → `growth-diagnosis`.
4. Especialistas acionados com PEDIDO; respondem com ENTREGA.
5. O orquestrador valida, prioriza, consolida e envia ao `quality-auditor`.
6. Plano apresentado; alterações preparadas aguardam aprovação registrada.

## Níveis de ação e onde cada um é garantido

| Nível | Garantia |
|---|---|
| 1–4 (analisar, recomendar, preparar, solicitar aprovação) | Permitidos; escrita restrita a `clients/`, `reports/`, `data/processed/` sem confirmação |
| 5 (executar) | `approval-validator` nega; `execution-policy.json` desligado na Fase 1 |
| Rede para APIs de ação | Permissões (`deny`) + `pre-execution-check` |

## Limitações conhecidas

- Rules e o conteúdo dos agentes são orientação; só permissões e hooks são garantias.
- A detecção de credenciais é por padrões conhecidos; não substitui cuidado humano.
- O isolamento de clientes é por caminho de arquivo (`clients/{slug}/`). Dados de cliente colados na conversa não são detectados.
- Hooks exigem `python3` no PATH. No Windows, pode ser preciso trocar `python3` por `python` ou `py` em `.claude/settings.json`.
- A detecção de ações de execução no Bash é por padrão de comando (`integrations/`, `--execute`, `--apply`, `--send`); integrações futuras devem seguir essa convenção.
