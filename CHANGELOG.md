# Changelog

Formato baseado em [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/) e [versionamento semântico](https://semver.org/lang/pt-BR/).

## [Não lançado]

### Adicionado
- Rodada 0 da homologação do piloto Entre Irmãos (`clients/entre-irmaos/history/2026-12-12-homologacao/`).
- Rodada 1 da homologação, com as respostas do dono registradas como `DECLARADO` no perfil (`clients/entre-irmaos/history/2026-12-12-homologacao-rodada1/`).

### Corrigido
- Pedido de avaliação feito a todos os clientes atendidos, sem filtrar por satisfação (`niches/hamburgueria/followup.md`, Skill `intelligent-followup`).

## [0.2.0] — 2026-12-12

### Adicionado
- Agentes do piloto A: `marketing-strategist`, `meta-ads-specialist`, `google-ads-specialist`, `followup-specialist` (somente leitura; entregas voltam ao orquestrador).
- Skills `marketing-strategy`, `meta-ads`, `google-ads`, `intelligent-followup`, com referências oficiais datadas.
- Nicho `niches/hamburgueria/` (modelo de negócio, público, oferta, aquisição, funil, follow-up, indicadores; sem benchmarks sem fonte).
- Cliente `clients/entre-irmaos/` em onboarding, a partir de fontes públicas, com 12 perguntas da primeira rodada.
- Questionário `templates/client-onboarding.md`; `OPEN-QUESTIONS.md` e `SOURCES.md` no template de cliente.
- Fluxo de homologação `workflows/entre-irmaos/` (etapas, portões, 5 pedidos prontos, critérios de aceite, como executar).
- Testes do piloto (`tests/test_pilot.py`).

### Alterado
- `growth-orchestrator`: tabela de roteamento com os agentes do piloto e uso de fluxos prontos.

## [0.1.0] — 2026-12-12

### Adicionado
- Fundação do projeto (Fase 1): `CLAUDE.md`, `README.md`, `ROADMAP.md`, `VERSION`.
- `.claude/settings.json` com o `growth-orchestrator` como agente principal, permissões restritivas e hooks.
- Rules de governança: segurança, política de aprovação, integridade de dados, isolamento de clientes, padrões de marketing.
- Hooks `pre-execution-check`, `approval-validator` e `audit-logger` (Python 3, sem dependências).
- Agentes `growth-orchestrator` e `quality-auditor`.
- Skills `client-onboarding` e `growth-diagnosis`.
- Templates de Skill, agente, nicho, cliente, campanha, briefing criativo, relatórios semanal e mensal, follow-up, plano estratégico e auditoria.
- Protocolo de entrega entre agentes, visão de arquitetura e ADRs 0001 a 0003.
- Testes da Fase 1 (`tests/run-phase1.sh`).
- ADR 0004 com as definições da v1 e o protocolo de comunicação entre especialistas.
- Template `specialist-delivery.md`; entrega com contexto, diagnóstico, dados utilizados, recomendações, justificativas, hipóteses, riscos, indicadores e próxima ação.

### Alterado
- Orquestrador renomeado para `growth-orchestrator`.
- Template de Skill movido para `templates/skill-template.md`.
