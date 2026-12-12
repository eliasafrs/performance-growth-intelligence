# Follow-up — Hamburgueria

> A decisão de compra leva minutos. A cadência de referência da especificação (D0/D1/D2/D4/D7/D14/D30) vira uma cadência em minutos no mesmo turno para quem está pedindo, e em semanas para recompra.
> Todos os intervalos abaixo são pontos de partida (`HIPÓTESE`) a ajustar com horário, tempo de entrega e intervalo de recompra de cada cliente.

## Situações (especificação, item 5.1)
| # | Situação | Base legal típica | Objetivo | Quando (partida) | Máx. toques | Encerra quando |
|---|---|---|---|---|---|---|
| 1 | Pediu cardápio e não pediu | Atendimento (cliente iniciou) | Levar ao pedido | Minutos depois, no mesmo turno | 1 | Sem resposta no turno |
| 2 | Perguntou sobre produto e sumiu | Atendimento | Responder e levar ao pedido | Minutos depois | 1 | Sem resposta no turno |
| 3 | Iniciou pedido e não finalizou | Atendimento | Tirar a dúvida que travou | Minutos depois | 1 | Sem resposta |
| 4 | Não concluiu pagamento | Atendimento | Facilitar pagamento | Poucos minutos | 2 | Sem resposta ou desistência |
| 5 | Pedido entregue | Atendimento, se na janela do canal | Saber como foi; pedir avaliação a todos, sem filtrar por satisfação e sem incentivo | Depois da entrega | 1 | Uma mensagem |
| 6 | Cliente recorrente | Promocional: exige consentimento | Lembrar no dia habitual | Semanal no máximo | 1 por semana | Pedido de parar |
| 7 | Comprou um produto específico | Promocional: exige consentimento | Sugerir complemento ou novidade relacionada | Próxima janela de compra | 1 | Pedido de parar |
| 8 | Inativo | Promocional: exige consentimento | Reativar com novidade (sem desconto não autorizado) | ~30 dias sem pedido | 2 (ex.: 30 e 60 dias) | Sem resposta após o segundo |

## Regras do nicho
- Nunca mandar mensagem promocional sem consentimento registrado.
- Fora da janela de atendimento do canal, mensagens iniciadas pela empresa seguem as regras do canal (modelos aprovados na WhatsApp Business Platform).
- Respeitar horário de funcionamento.
- Consultar a conversa antes de cada mensagem.
