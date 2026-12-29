# Performance Growth Intelligence (PGI)

Ecossistema de especialistas de IA para marketing de performance, aquisição de clientes, inteligência comercial e conversão de vendas, construído sobre o Claude Code (agentes, Skills, rules, permissões e hooks).

> Não queremos simplesmente gerar leads. Queremos gerar clientes, vendas, receita e crescimento sustentável.

## Estado atual

**Fase 1 — Fundação** (versão em `VERSION`). O sistema trabalha em modo de análise e preparação: não publica anúncios, não envia mensagens e não altera nada nas contas. Desde o ADR 0005 lê Meta Ads, Google Ads e GA4 pelos conectores oficiais, só em modo leitura (`docs/integrations/guia-conexao.md`).

Disponível nesta fase:

- `growth-orchestrator`: ponto de entrada; diagnostica, aciona especialistas e consolida planos.
- `quality-auditor`: confere cada entrega contra as regras antes de ela chegar a você.
- Skills `client-onboarding` e `growth-diagnosis`.
- Piloto A (Entre Irmãos Burguer): `marketing-strategist`, `meta-ads-specialist`, `google-ads-specialist` e `followup-specialist`, com o nicho hamburgueria, o perfil do cliente e o fluxo de homologação em `workflows/entre-irmaos/`.
- Aquisição: `tracking-specialist`, `creative-specialist`, `copywriting-specialist`, `cro-specialist`.
- Comercial: `lead-management-specialist`, `sales-specialist`, `crm-specialist`.
- Dados: `analytics-specialist`, `financial-specialist`, `growth-specialist`, `competitor-specialist`.
- Nichos: `hamburgueria-specialist` e `isp-specialist` (provedor de internet); a Skill `niche-builder` cria novos.
- Governança por rules, permissões e hooks.
- Templates de Skill, agente, nicho, cliente, campanha, briefing, relatório e follow-up.

O que vem depois está no [ROADMAP.md](ROADMAP.md).

## Requisitos

- Claude Code (testado com 2.1.346).
- Python 3.9 ou mais novo, para os hooks e testes. Nenhuma dependência externa.
- Git.

## Como usar

```bash
cd performance-growth-intelligence
claude
```

A sessão já começa como `growth-orchestrator`. Exemplos de pedido:

- "Vamos fazer o onboarding de um cliente novo, uma hamburgueria."
- "O Entre Irmãos recebe muitas mensagens no WhatsApp mas vende pouco. Por quê?"

Dados de mídia, CRM e vendas entram como arquivos que você coloca em `data/imports/` (fora do Git) ou cola na conversa.

## Testes

```bash
./tests/run-phase1.sh
```

## Estrutura

```text
.claude/
  settings.json      permissões, hooks e agente principal
  agents/            quem atua
  skills/            como se faz
  rules/             governança
  hooks/             verificações automáticas e auditoria
niches/              conhecimento por segmento
clients/             um diretório por cliente
templates/           modelos padronizados
docs/                arquitetura, protocolo e decisões (ADRs)
tests/               validação da fundação
data/, logs/         dados importados e auditoria (fora do Git)
```

## Segurança

Nunca coloque senhas, tokens ou chaves em arquivos do repositório. Os hooks bloqueiam a gravação de padrões conhecidos de credenciais, mas a responsabilidade continua sendo de quem opera. Veja `.claude/rules/security.md`.
