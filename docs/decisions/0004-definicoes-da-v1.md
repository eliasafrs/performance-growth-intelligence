# ADR 0004 — Definições da v1 e protocolo de comunicação entre especialistas

- **Status:** aceito · **Data:** 2026-12-12 · **Decidido por:** Eliasaf

## Contexto
Com a fundação montada (ADRs 0001 a 0003), o responsável definiu o escopo da primeira versão e o piloto que vai validá-la.

## Decisões

| # | Tema | Definição |
|---|---|---|
| 1 | Plataforma | Claude Code |
| 2 | Primeira versão | Somente Skills e Subagents |
| 3 | Aplicativo próprio | Apenas em fase futura |
| 4 | APIs externas | Não integrar inicialmente |
| 5 | Banco de dados | Não é necessário na v1; arquivos Markdown e CSV no repositório e em `data/` |
| 6 | Linguagem auxiliar | Python, quando necessário (hooks e testes já usam Python 3 sem dependências) |
| 7 | CRM | Em aberto até conhecermos as ferramentas dos pilotos |
| 8 | Operação | Semiautomatizada, com aprovação humana para ações externas (ADR 0003, `approval-policy.md`) |
| 9 | Uso inicial | Operação interna da agência, preparada para múltiplos clientes (`client-isolation.md`) |

### Nomes e organização
- O orquestrador se chama `growth-orchestrator` (nome da especificação original e da árvore da v1). Continua como sessão principal (ADR 0002).
- Skills ficam planas em `.claude/skills/{nome}/`, formato garantido pela documentação do Claude Code. A categoria (orchestration, acquisition, commercial, intelligence, niche) vai em `metadata.layer` no frontmatter. Decisão do responsável em 2026-12-12.
- `quality-auditor` permanece como revisor do plano final.

### Protocolo de comunicação entre especialistas
Toda ENTREGA de especialista tem nove campos obrigatórios: **contexto, diagnóstico, dados utilizados, recomendações, justificativas, hipóteses, riscos, indicadores e próxima ação**. Especificação em `docs/architecture/protocolo-de-entrega.md`, seção 3; modelo em `templates/specialist-delivery.md`. O formato é Markdown com cabeçalho YAML, legível por pessoas e processável por máquina.

### Piloto e homologação
- Primeiro piloto: **Entre Irmãos Burguer** (hamburgueria), com cinco agentes: `growth-orchestrator`, `marketing-strategist`, `meta-ads-specialist`, `google-ads-specialist`, `followup-specialist`.
- O fluxo de homologação percorre diagnóstico, planejamento de aquisição, estratégia local e follow-up comercial, consolidados em um plano único.
- Tudo em modo análise e recomendação: nenhuma campanha executada, conta modificada, mensagem enviada ou ação comercial.
- Segundo piloto (provedor ISP) só depois de validar o primeiro.

## Consequências
- Prioridade na qualidade dos especialistas, na comunicação entre eles e na validação de um fluxo comercial completo, em vez de quantidade de agentes.
- Sem banco nem API, os dados do piloto entram por arquivos que o responsável fornece; dados pessoais ficam em `data/`, fora do Git.
- Para evoluir para um aplicativo próprio no futuro, o que já fica preparado: o protocolo PEDIDO/ENTREGA com cabeçalho YAML (vira contrato de API), os perfis de cliente em arquivos estruturados (viram tabelas) e a política de aprovação (vira fluxo de aprovação do app). Nada disso exige código novo agora.
- O ROADMAP passa a seguir o piloto: os quatro especialistas do piloto entram antes dos demais da Fase 2.
