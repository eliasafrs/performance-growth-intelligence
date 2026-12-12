---
tipo: PEDIDO
id: PED-entre-irmaos-20261212-11
modelo: workflows/entre-irmaos/pedidos/PED-01.md (adaptado para a rodada 1: contexto e dados do dono)
rodada: 1
cliente: entre-irmaos
especialista: growth-orchestrator (Skill growth-diagnosis)
etapa_metodologia: [1, 12]
nivel_de_acao_maximo: analisar
prazo_relativo: nesta_sessao
depende_de: []
---

## Pergunta
Em que etapa do funil está o maior limitador de pedidos confirmados com margem da Entre Irmãos, e quais dados faltam para confirmar? Na rodada 1: o gargalo priorizado na rodada 0 (H1) se confirma ou cai com os dados do dono, e o que limita a meta de 5x os pedidos de delivery?

## Contexto
Hamburgueria com balcão e delivery na Vila Itaim (Zona Leste de SP). Vende no balcão (maior canal), pelo WhatsApp (e carrinho do site que fecha no WhatsApp) e pelo iFood (1º mês). Já investe em Meta e Google. Meta do dono: 5x os pedidos de delivery. Ponto de partida: ENT-entre-irmaos-20261212-01 (rodada 0; H1 e H3 priorizadas, mensuração como condição).

## Dados fornecidos
| Dado | Valor | Origem | Fonte |
|---|---|---|---|
| Canal principal | Balcão ("a maior parte") | DECLARADO | Dono, via Eliasaf, 2026-12-12 (resposta 2) |
| Pedidos pelo WhatsApp | "uns 30"; por mês é HIPÓTESE | DECLARADO / HIPÓTESE | Idem (resposta 2) |
| iFood | 1º mês, volume não informado | DECLARADO | Idem (resposta 2) |
| Ticket médio | Desconhecido | DECLARADO | Idem (resposta 3) |
| Comissão iFood | 30% | DECLARADO | Idem (resposta 4) |
| Custo do maior lanche | R$ 20,00 (provável CMV do Mais Que Abundante, R$ 52,90) | DECLARADO / HIPÓTESE | Idem (resposta 4); site, 2026-12-12 |
| Capacidade | Até 100 pedidos/hora (a confirmar) | DECLARADO | Idem (resposta 5) |
| Área de entrega | 6 bairros (BUSINESS.md); taxa não confirmada | DECLARADO | Idem (resposta 6) |
| Mídia atual | Meta R$ 450/mês; Google R$ 150/mês; resultados desconhecidos | DECLARADO | Idem (resposta 8) |
| Atendimento | Uma atendente responde a maior parte (HIPÓTESE); quer chatbot (fase futura) | DECLARADO / HIPÓTESE | Idem (resposta 10) |
| Base e consentimento | Guarda contatos; autorização declarada sem prova | DECLARADO | Idem (resposta 11) |
| Meta | 5x os pedidos de delivery, linha de base desconhecida | DECLARADO | Idem (resposta 12) |
| Site | Só hambúrgueres com itens; sem horário, área e taxa | PÚBLICO | Site, 2026-12-12 |

## Lacunas conhecidas
Pedidos por canal com número, ticket, custos por pedido, dias e horários, resultados da mídia, processo no WhatsApp, rastreamento. Seguir sem eles; o diagnóstico separa o que os dados declarados confirmam ou refutam do que segue como hipótese.

## Escopo
- Incluir: funil do nicho com os dados declarados, revisão de H1 a H5, hipóteses novas, mensuração, capacidade, margem por pedido como fórmula/faixa, plano de investigação.
- Fora do escopo: estratégia, planos de mídia e mudanças de orçamento.

## Formato esperado
ENTREGA com os artefatos da Skill `growth-diagnosis` (funil, diagnóstico, plano de investigação).
