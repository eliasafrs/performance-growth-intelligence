---
nicho: hamburgueria
nome: Hamburgueria (delivery, salão e retirada)
versao: 0.1.0
status: ativa
atualizado_em: 2026-12-12
---

# Nicho: Hamburgueria

> Conhecimento genérico do segmento, sem dados de clientes. Não há benchmarks numéricos nesta versão: nenhum foi documentado com fonte. Compare cada cliente com o próprio histórico.
> Base: especificação PGI, item 5.1.

## Arquivos
| Arquivo | Conteúdo |
|---|---|
| `NICHE.md` | Modelo de negócio, custos, sazonalidade, operação, regras |
| `audience.md` | Públicos, personas, jornada |
| `offers.md` | Cardápio como alavanca: ticket, combos, adicionais, recorrência |
| `acquisition.md` | Meta Ads, Google e presença local |
| `sales-funnel.md` | Funil, atendimento no WhatsApp, objeções |
| `followup.md` | Situações e cadências |
| `kpis.md` | Indicadores do nicho |

## 1. Como o negócio ganha dinheiro
- Receita por pedido, com ticket formado por lanche + acompanhamentos + bebida + sobremesa + adicionais.
- Compra de impulso e recorrente: a mesma pessoa pode pedir várias vezes por mês.
- Canais de venda típicos: marketplaces de delivery, WhatsApp, site próprio com carrinho, telefone, salão e retirada.

## 2. Custos que afetam marketing
| Custo | Por que importa |
|---|---|
| CMV (insumos) por item | Define a margem de cada lanche, combo e adicional |
| Comissão de marketplace e taxas de pagamento | Pode fazer o mesmo pedido ter margem muito diferente por canal |
| Entrega (própria, terceirizada, do marketplace) | Custo por pedido que cresce com a distância |
| Embalagem | Custo fixo por pedido |
| Atendimento | Pedidos que fecham em conversa consomem tempo da equipe no pico |

Regra do nicho (especificação): **uma campanha que gera muitos pedidos não é necessariamente lucrativa.** Toda recomendação considera margem por pedido e custo operacional.

## 3. Sazonalidade e demanda
- Concentração no jantar e nos fins de semana é comum, mas o padrão de cada loja vem dos dados dela.
- Datas comemorativas, eventos esportivos e clima alteram a demanda; registrar o efeito no histórico do cliente.

## 4. Particularidades operacionais
- **Capacidade da cozinha no pico** é o limite de escala: anúncio no pico com cozinha cheia aumenta atraso, cancelamento e avaliação ruim.
- **Raio de entrega** define a segmentação de mídia; fora dele, todo clique é desperdício.
- **Tempo de entrega** afeta conversão e recompra.
- **Horário de funcionamento** limita veiculação e follow-up.
- Pedido que fecha em conversa no WhatsApp depende de alguém registrar o pedido como confirmado para que a venda seja medida.

## 5. Objetivos comerciais típicos (especificação)
Aumentar pedidos, faturamento, ticket médio e recorrência; recuperar inativos; melhorar a rentabilidade do delivery; reduzir dependência de aplicativos de terceiros; construir base própria de clientes.

## 6. Regras do nicho
- Pedido só conta como venda quando confirmado (pago ou entregue, conforme o cliente definir).
- Não anunciar fora do raio de entrega nem fora do horário de funcionamento.
- Não enviar mensagens promocionais sem base legal e autorização.
- Deslocar pedidos do marketplace para o canal próprio só com cuidado para não perder volume total: o marketplace também traz clientes novos.

## Fontes
| Fonte | Tema | Local | Consultado em |
|---|---|---|---|
| Especificação PGI, item 5.1 | Nicho hamburgueria | `PROJETO-PGI.txt` | 2026-12-12 |
