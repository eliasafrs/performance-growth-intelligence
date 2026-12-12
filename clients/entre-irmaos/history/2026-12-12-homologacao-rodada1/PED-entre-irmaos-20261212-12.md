---
tipo: PEDIDO
id: PED-entre-irmaos-20261212-12
modelo: workflows/entre-irmaos/pedidos/PED-02.md (adaptado para a rodada 1)
rodada: 1
cliente: entre-irmaos
especialista: marketing-strategist
etapa_metodologia: [3, 4]
nivel_de_acao_maximo: recomendar
prazo_relativo: nesta_sessao
depende_de: [ENT-entre-irmaos-20261212-11]
---

## Pergunta
Qual estratégia leva os pedidos de delivery confirmados da Entre Irmãos a 5 vezes a linha de base em 3 meses, com margem positiva por pedido em cada canal e dentro da capacidade? E que restrições os especialistas de Meta, Google e follow-up devem respeitar, incluindo o tratamento da verba que já roda (R$ 600/mês)?

## Contexto
- Diagnóstico aprovado no G1 (ENT-entre-irmaos-20261212-11). Gargalo principal provável: **demanda de delivery**. Prioridades: H6 (verba atual sem medição), H1 (fricção no canal próprio: horário, área e taxa fora do site) e H7 (clientes do balcão não viram clientes de delivery). H4 (visibilidade local), H3 (cardápio/ticket, agora mais ligado à margem) e H2 (atendimento) vêm depois. H5 (dependência do iFood) foi descartada, e a capacidade da cozinha foi descartada por enquanto.
- O balcão é o maior canal. O iFood está no 1º mês e passa a ser uma **decisão de canal** (descoberta com margem menor), não um gargalo.
- **Condições do G1 (Eliasaf, 2026-12-12):** E3/E4 avaliam a verba atual como recomendação ao dono. O PGI não executa nenhuma mudança de orçamento. Qualquer recomendação de aumento de verba sai condicionada à medição de pedido confirmado e marcada como **decisão do dono**.
- Ponto de partida estratégico: ENT-entre-irmaos-20261212-02 (rodada 0; tese, restrições R1–R19, portões V1–V6). Revise o que os dados novos confirmam, mudam ou derrubam. Não repita o que continua igual, cite.

## Dados fornecidos
| Dado | Valor | Origem | Fonte |
|---|---|---|---|
| Canal principal | Balcão ("a maior parte"), sem número | DECLARADO | Dono, via Eliasaf, 2026-12-12 (resposta 2) |
| Pedidos de delivery pelo WhatsApp/site | ~30, os mesmos ~30 entregues nos 6 bairros; "por mês" é HIPÓTESE | DECLARADO / HIPÓTESE | Idem (respostas 2 e 6 + esclarecimento) |
| iFood | 1º mês, volume não informado; comissão 30% (não se sabe se inclui entrega e pagamento) | DECLARADO | Idem (respostas 2 e 4) |
| Ticket médio | Desconhecido em todos os canais | DECLARADO | Idem (resposta 3) |
| Custo do "maior lanche" | R$ 20,00 (provável CMV do Mais Que Abundante) | DECLARADO / HIPÓTESE | Idem (resposta 4) |
| Preços | 10 hambúrgueres, R$ 25,90 a R$ 52,90; preço do iFood não verificado | PÚBLICO | Site, 2026-12-12 |
| Margem (faixa) | Mais Que Abundante: ≤ R$ 32,90 próprio; ≈ R$ 17,03 iFood se o preço for igual. Pão Nosso, pior caso: ≥ R$ 5,90 próprio; ≥ −R$ 1,87 iFood. Tudo antes de embalagem, entrega e taxa | ESTIMADO | `BUSINESS.md`; ENT-11 |
| Capacidade | Até 100 pedidos/hora; falta confirmar entregadores, atendimento, dias e horários | DECLARADO | Idem (resposta 5) |
| Área de entrega | Vila Itaim, Jardim Romano, Vila Nova Itaim, Vila Seabra, Jardim Silva Teles, Vila Aymoré; taxa por faixa sem dado | DECLARADO | Idem (resposta 6 + esclarecimento) |
| Itens além de hambúrgueres | "os mesmos do site"; abas Combos, Porções, Bebidas e Sobremesas vazias no site | DECLARADO / PÚBLICO | Idem (resposta 7); site, 2026-12-12 |
| Mídia atual | Meta R$ 450/mês; Google R$ 150/mês; resultados desconhecidos; sem exportações | DECLARADO | Idem (resposta 8) |
| Relação mídia ÷ pedidos WhatsApp | R$ 20 (600 ÷ 30), que não é custo por pedido | ESTIMADO | ENT-11 |
| Atendimento | Uma atendente responde a maior parte (HIPÓTESE); quer chatbot (fase futura, fora de escopo) | DECLARADO / HIPÓTESE | Idem (resposta 10) |
| Base | Contatos guardados; autorização declarada **sem prova** | DECLARADO | Idem (resposta 11) |
| Meta | 5x os pedidos de delivery; prazo de 3 meses (HIPÓTESE); se inclui iFood não foi dito | DECLARADO | Idem (resposta 12) |

## Lacunas conhecidas
S1 (pedidos por canal; unidade dos 30), S2 (custos por pedido, taxa de entrega), S3 (dias, horários, entregadores, atendentes), S4 (itens), S5 (exportações da mídia), S7 (prova de consentimento), S8 (meta inclui iFood?). **Siga sem elas.** Metas, custo por pedido máximo e qualquer verba saem como fórmula ou faixa com os dados declarados. Nenhum valor novo de verba em reais.

## Escopo
- Incluir:
  - tese revisada;
  - mapa de canais (balcão como fonte de clientes de delivery, WhatsApp/site, iFood, Meta, Google, orgânico) com o papel de cada um na meta 5x e a margem de cada um;
  - decomposição da meta 5 × B por canal e por etapa (fórmula com B, I e taxas);
  - checagem escala × capacidade;
  - **CPP_max por canal calculado a partir da margem informada** (fórmula + faixa);
  - estratégia local nos 6 bairros declarados, com a regra do homônimo Itaim Bibi;
  - ofertas: só as autorizadas, sem desconto;
  - posição estratégica sobre a verba atual, com as condições do G1;
  - restrições revisadas;
  - briefings para E3 (Meta), E4 (Google) e E5 (follow-up).
- Fora do escopo: estrutura de campanhas, palavras-chave, textos de mensagens, mudança de orçamento, escolha de ferramenta de chatbot.

## Formato esperado
ENTREGA no protocolo (nove campos + lacunas, dependências, aprovações, artefatos), com os artefatos da Skill `marketing-strategy`. Todo número com rótulo de origem; `ESTIMADO` com a conta; `HIPÓTESE` com como testar. O orquestrador grava a entrega como `ENT-entre-irmaos-20261212-12`; a entrega deve usar esse id e `responde_a: PED-entre-irmaos-20261212-12`.
