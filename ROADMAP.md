# Roadmap

Cada fase termina com apresentação dos resultados, testes e aprovação antes da próxima. Integrações externas e ações reais só com aprovação explícita.

## Fase 1 — Fundação (atual)

- [x] Estrutura do projeto e `CLAUDE.md`
- [x] Governança: rules, permissões restritivas, hooks (`pre-execution-check`, `approval-validator`, `audit-logger`)
- [x] Agentes `growth-orchestrator` e `quality-auditor`
- [x] Skills `client-onboarding` e `growth-diagnosis`
- [x] Templates: Skill, agente, nicho, cliente, campanha, briefing, relatório, follow-up, plano estratégico, auditoria
- [x] Protocolo de entrega, documentação de arquitetura e ADRs
- [x] Testes da fundação
- [ ] Teste de carregamento no Claude Code da máquina do responsável
- [x] Definições da v1 registradas (ADR 0004)
- [ ] Aprovação da fase

## Piloto A — Entre Irmãos Burguer (atual, ADR 0004)

- Onboarding do cliente em `clients/entre-irmaos/` e nicho `niches/hamburgueria/`.
- Agentes do piloto: `marketing-strategist`, `meta-ads-specialist`, `google-ads-specialist`, `followup-specialist`, com suas Skills.
- Fluxo de homologação em `workflows/entre-irmaos/`: diagnóstico, aquisição, estratégia local e follow-up, consolidados em um plano único.
- Somente análise e recomendação.
- [x] Estrutura pronta (v0.2.0) · [ ] Rodada 0 da homologação · [ ] Respostas do dono · [ ] Rodada 1 · [ ] Aprovação do piloto

## Integrações com Meta e Google (antecipadas, ADR 0005)

- [x] Etapa 1 — ADR 0005, hooks com política de leitura, `.mcp.json` com os conectores oficiais, `integrations/` (pedidos confirmados e Conversions API em simulação), Skill `tracking-implementation`, guias e testes (v0.3.0)
- [ ] Etapa 2 — Conectar em leitura na máquina do responsável (`docs/integrations/guia-conexao.md`)
- [ ] Etapa 3 — Tag Manager, Pixel e GA4 no site do Entre Irmãos (`docs/integrations/guia-medicao-site.md`)
- [ ] Etapa 4 — Planilha de pedidos confirmados em uso; envio à Conversions API só com ADR que ligue esse tipo de execução e aprovação por envio
- Depois: escrita nas contas com aprovação por ação, WhatsApp, conversões offline do Google, painel

## Fase 2 — Especialistas centrais

Agentes: `marketing-strategist`, `meta-ads-specialist`, `google-ads-specialist`, `tracking-specialist`, `creative-specialist`, `copywriting-specialist`, `cro-specialist`, `analytics-specialist`.
Skills: `campaign-planning`, `meta-ads`, `google-ads`, `tracking-implementation`, `creative-strategy`, `performance-copywriting`, `landing-page-optimization`, `performance-analysis`, `campaign-audit`.
Conhecimento: `knowledge/platforms/`, `knowledge/marketing/`, `knowledge/copywriting/`, `knowledge/psychology/`.

## Fase 3 — Inteligência comercial

Agentes: `followup-specialist`, `sales-specialist`, `crm-specialist`, `financial-specialist`.
Skills: `lead-qualification`, `intelligent-followup`, `sales-conversion`, `crm-management`, `financial-analysis`.
Conhecimento: `knowledge/sales/`, `knowledge/crm/`, `knowledge/finance/`.

## Fase 4 — Especialização por nicho

- Skill `niche-builder`.
- `niches/hamburgueria/` e `niches/isp/` (inclui `geographic-strategy.md`).
- Clientes piloto: `clients/entre-irmaos/` e `clients/isp-pilot/` (nome definitivo a confirmar).

## Fase 5 — Operação e dados

- Skills `growth-experiments`, `competitor-research`.
- `workflows/` (onboarding, strategy, campaign-launch, optimization, lead-recovery, reporting, approval).
- `data/schemas/` para importação de exportações de mídia e CRM.
- Testes de agentes e workflows, avaliações (`tests/evaluations/`).

## Fase 6 — Expansão

- `integrations/` para WhatsApp e CRM, sempre em modo leitura primeiro (Meta, Google Ads e GA4 foram antecipados pelo ADR 0005; CRM leve com código de origem no ADR 0006; etapa 2 com Chatwoot e Cloud API depende de novo ADR).
- Novos nichos, automações e dashboards.
- `knowledge/benchmarks/` apenas com fontes documentadas.
