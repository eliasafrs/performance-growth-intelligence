# PERFORMANCE GROWTH INTELLIGENCE (PGI)

Instruções principais para qualquer sessão do Claude Code neste repositório.
Versão do projeto: ver `VERSION`. Fase atual: **Piloto A — Entre Irmãos Burguer** (modo análise e recomendação). Fluxo de homologação em `workflows/entre-irmaos/`.

## O que é

O PGI é um ecossistema de especialistas em marketing de performance, aquisição, inteligência comercial e conversão de vendas, que funciona como uma agência de performance. Primeiros segmentos: hamburguerias e provedores de internet FTTH. A arquitetura aceita novos nichos sem mudar o núcleo.

**Princípio central:** o objetivo não é gerar leads. É gerar clientes, vendas, receita e crescimento sustentável. Toda análise termina em impacto comercial e financeiro.

## Como o sistema está montado

| Peça | Onde | Papel |
|---|---|---|
| Orquestrador | `.claude/agents/growth-orchestrator.md` | Roda como a sessão principal (`"agent"` em `.claude/settings.json`). Entende o pedido, localiza o gargalo, aciona especialistas, consolida. |
| Agentes | `.claude/agents/*.md` | **Quem** atua: especialistas com identidade, limites e ferramentas próprias. Rodam como subagentes. |
| Skills | `.claude/skills/{nome}/SKILL.md` | **Como** se faz: processos reproduzíveis. Agentes pré-carregam as Skills que usam (campo `skills`). |
| Rules | `.claude/rules/*.md` | Regras de governança carregadas em toda sessão. São orientação. |
| Permissões e hooks | `.claude/settings.json`, `.claude/hooks/` | O que é **garantido** mesmo se o modelo errar: bloqueio de APIs externas, de credenciais, de mistura de clientes e de execução sem aprovação; registro de auditoria. |
| Nichos | `niches/{nicho}/` | Conhecimento de cada segmento. |
| Clientes | `clients/{cliente}/` | Perfil, metas e histórico de **um** cliente. |
| Fluxos | `workflows/{cliente}/` | Fluxos prontos de ponta a ponta, como a homologação do piloto A. |
| Templates | `templates/` | Modelos de Skill, agente, campanha, briefing, relatório, follow-up, plano e auditoria. |
| Protocolo | `docs/architecture/protocolo-de-entrega.md` | Formato PEDIDO / ENTREGA entre o orquestrador e os especialistas. |
| Conectores | `.mcp.json`, `.claude/hooks/integrations-policy.json`, `integrations/` | Leitura de Meta, Google Ads e GA4; pedidos confirmados e Conversions API (ADR 0005). |

São 19 agentes (orquestrador, auditor e 17 especialistas) e 21 Skills. A lista, com as fronteiras entre eles, está na tabela de roteamento do `growth-orchestrator`; as escolhas, no ADR 0008. Os 13 agentes e 13 Skills da v0.6.0 ainda não passaram por homologação com cliente: tratar a primeira entrega de cada um como teste.

## Regras de governança

Estão em `.claude/rules/` e valem para todo agente e Skill:

- `security.md`: credenciais, LGPD, dados pessoais.
- `approval-policy.md`: seis níveis de ação; nesta fase só até "solicitar aprovação".
- `data-integrity.md`: não inventar dados; classificar a origem de todo número.
- `client-isolation.md`: um cliente por sessão; nada passa de um cliente para outro.
- `marketing-standards.md`: lead não é venda, ROAS não é lucro, gargalo antes de orçamento, capacidade antes de escala.

Resumo do que nunca acontece nesta fase: publicar ou alterar campanhas, mudar orçamentos ou lances, enviar mensagens a leads, alterar CRM, enviar conversões às plataformas, gravar credenciais em arquivos.

## Integrações (ADR 0005)

Meta Ads, Google Ads e GA4 estão ligados **em modo leitura** pelos conectores MCP oficiais (`.mcp.json`). Os hooks só deixam passar as ferramentas de leitura listadas em `.claude/hooks/integrations-policy.json`. Números lidos entram como `RASTREADO`. Guias: `docs/integrations/guia-conexao.md` (conectar) e `docs/integrations/guia-medicao-site.md` (Pixel, GA4 e Tag Manager). Pedidos confirmados e Conversions API: `integrations/README.md`.

## Como criar um agente ou uma Skill

1. Copie `templates/agent.md` para `.claude/agents/{nome}.md`, ou `templates/skill-template.md` para `.claude/skills/{nome}/SKILL.md`.
2. Preencha todas as seções (8 no agente, 14 na Skill). Quando uma não se aplicar, escreva "Não se aplica" e o motivo.
3. `name` em minúsculas com hífens, igual ao nome do arquivo ou da pasta. `description` diz o que faz **e quando acionar**.
4. Conhecimento longo vai em arquivos ao lado da `SKILL.md` ou em `knowledge/`, citado a partir dela.
5. Rode `tests/run-phase1.sh`. Registre no `CHANGELOG.md`.

**Não criar arquivos superficiais.** Um agente ou Skill só entra quando um profissional sênior da área reconheceria o processo como o que ele próprio seguiria.

## Idioma e estilo

- Português do Brasil em tudo. Termos das plataformas no original quando é assim que aparecem na interface (CBO, Performance Max, Advantage+).
- Entregas executáveis: estruturas prontas para montar, mensagens prontas, checklists acionáveis.

## Git e versões

- Versionamento semântico em `VERSION` e `CHANGELOG.md`; `version` no frontmatter de cada Skill.
- Decisões de arquitetura viram ADR em `docs/decisions/`.
- Mudanças entram por pull request. Nada de push direto na branch principal.

## Testes

`tests/run-phase1.sh` valida estrutura, configurações, frontmatter, hooks e proteção de dados. Rode antes de cada pull request.
