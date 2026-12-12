# Fluxo de homologação — Entre Irmãos Burguers (Piloto A)

Valida a arquitetura da v1 (ADR 0004) num fluxo comercial completo: **diagnóstico → estratégia → Meta Ads → Google local → follow-up → plano único**, com cinco agentes e o `quality-auditor` na revisão final.

**Modo:** só análise e recomendação. Nenhuma campanha executada, conta modificada, mensagem enviada ou ação comercial. Os hooks bloqueiam qualquer tentativa.

## Arquivos
| Arquivo | O que é |
|---|---|
| `homologacao.md` | O fluxo: etapas, quem faz, entradas, saídas, portões |
| `pedidos/PED-01` a `PED-05` | Os blocos PEDIDO prontos que o orquestrador envia a cada especialista |
| `criterios-de-aceite.md` | O que precisa ser verdade para o piloto ser considerado homologado |
| `como-executar.md` | Passo a passo e o texto para iniciar a execução no Claude Code |

## Saídas
Cada execução gera `clients/entre-irmaos/history/{AAAA-MM-DD}-homologacao/` com briefing, pedidos, entregas, auditoria e plano consolidado.

## Duas rodadas
1. **Rodada 0 (agora, sem dados do dono):** roda com o perfil público. O resultado esperado é um plano **condicionado**: estrutura, lógica e perguntas, sem orçamento nem metas numéricas. Serve para homologar a comunicação entre os agentes e as regras.
2. **Rodada 1 (com as 12 respostas da primeira rodada de onboarding):** roda de novo com os dados confirmados. Serve para homologar a qualidade das recomendações.
