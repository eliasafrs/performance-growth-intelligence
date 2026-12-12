# Questionário de onboarding de cliente

> Usado pela Skill `client-onboarding`. Seis blocos: os três do item 8 da especificação (empresa, marketing, comercial), acessos e governança, complemento do nicho e metas. Cerca de 40 minutos em conversa guiada.

## Regras de aplicação
- Perguntar o que não está em fonte pública. O que já é público entra no perfil como `PÚBLICO` e vira confirmação ("vi isto no site, está certo?").
- Pedir números com período e fonte (ex.: "pedidos de novembro, relatório do iFood"). Faixa aproximada vale, marcada como `DECLARADO`.
- **Nunca pedir senhas.** Acessos são concedidos como parceiro ou usuário de leitura nas próprias plataformas.
- "Não sei" é resposta válida e vira `PENDENTE` com responsável e prazo.
- Primeira rodada: as perguntas que destravam diagnóstico (no máximo 12). O resto numa segunda conversa.

## Bloco A — Empresa
| # | Pergunta | Formato | Usado por |
|---|---|---|---|
| A1 | Razão social, nome fantasia e CNPJ | Texto | growth-orchestrator |
| A2 | Segmento e modelo de venda, e o peso de cada um no faturamento | % por modelo | marketing-strategist |
| A3 | Endereço de cada unidade | Lista | meta-ads, google-ads |
| A4 | Produtos e serviços principais, com preço atual | Cardápio ou tabela | marketing-strategist |
| A5 | Mais vendidos e de maior margem | Top 5 de cada | marketing-strategist |
| A6 | Diferenciais na visão do dono e o que os clientes elogiam | Texto | marketing-strategist |
| A7 | Público-alvo: quem compra, perfil, de onde vem | Texto | meta-ads |
| A8 | Regiões atendidas: raio, bairros ou cobertura, com taxa por faixa | Lista ou mapa | meta-ads, google-ads |
| A9 | Concorrentes diretos (até 5) e por que o cliente escolheria cada um | Lista | marketing-strategist |
| A10 | Ticket médio por canal, com período | R$ por canal | marketing-strategist |
| A11 | Margem: custo do produto, comissões, entrega ou instalação, embalagem | % ou R$ | marketing-strategist |
| A12 | Capacidade operacional: volume máximo por hora/dia/semana, horários, gargalos | Número e texto | growth-orchestrator |
| A13 | Meta de faturamento e prazo | R$ e data | growth-orchestrator |
| A14 | Meta de vendas | Número | growth-orchestrator |

## Bloco B — Marketing
| # | Pergunta | Formato | Usado por |
|---|---|---|---|
| B1 | Existe conta de anúncios Meta e Business Manager? Quem administra? | Sim/não e responsável | meta-ads |
| B2 | Existe conta Google Ads? Quem administra? | Sim/não e responsável | google-ads |
| B3 | Perfis oficiais de Instagram e Facebook (inclusive antigos) | Links | meta-ads |
| B4 | Site e páginas: quem mantém, plataforma, se o carrinho fecha pedido | Texto | tracking |
| B5 | Google Business Profile: existe, quem acessa, nota e avaliações | Link | google-ads |
| B6 | Pixel da Meta, GA4 e GTM instalados? | Sim/não | tracking |
| B7 | Histórico de campanhas: o que rodou, quando, quanto custou, resultado | Texto ou prints | meta-ads, google-ads |
| B8 | Investimento mensal atual por canal (inclui impulsionamento e anúncios em marketplaces) | R$ por canal | growth-orchestrator |
| B9 | Resultados medidos: vendas, custo por venda, receita atribuída | Números com período | growth-orchestrator |
| B10 | Quem produz fotos, vídeos e posts? Há banco de imagens? | Texto | meta-ads |

## Bloco C — Comercial e atendimento
| # | Pergunta | Formato | Usado por |
|---|---|---|---|
| C1 | CRM ou sistema de pedidos usado | Nome | followup |
| C2 | WhatsApp comercial: app comum, Business ou API; catálogo; respostas automáticas | Texto | followup |
| C3 | Quantas pessoas atendem e em quais horários | Número e horários | growth-orchestrator |
| C4 | Horários de atendimento no WhatsApp | Horários | followup |
| C5 | Tempo médio de resposta (estimado ou medido) | Minutos | growth-orchestrator |
| C6 | Processo de venda do primeiro contato até a entrega ou instalação | Texto | growth-orchestrator |
| C7 | De cada 10 conversas, quantas viram venda? | Número | growth-orchestrator |
| C8 | Principais objeções ou dúvidas | Lista | followup |
| C9 | Motivos de perda e cancelamento | Lista | followup |
| C10 | Follow-up atual: contatam quem não fechou ou clientes inativos? | Texto | followup |
| C11 | Base de clientes: onde está, quantos contatos, se há consentimento para promoções | Número e texto | followup |

## Bloco D — Acessos e governança
| # | Pergunta | Formato | Usado por |
|---|---|---|---|
| D1 | Quem aprova recomendações e alterações (nome e canal) | Texto | growth-orchestrator |
| D2 | Acessos de leitura a conceder (anúncios, analytics, tags, Business Profile, marketplaces) | Lista | todos |
| D3 | Limite de investimento de teste que o dono aceita | R$ | growth-orchestrator |
| D4 | O que o PGI nunca deve fazer (ex.: oferecer desconto, falar em nome da empresa) | Lista | followup |

## Bloco E — Complemento do nicho
Usar as perguntas do nicho do cliente.

### Hamburgueria
| # | Pergunta | Formato | Usado por |
|---|---|---|---|
| E1 | Pedidos por canal no último mês: marketplace, WhatsApp, site, salão, retirada | Número por canal | growth-orchestrator |
| E2 | Dias e horários de maior demanda; dias fracos | Grade semanal | meta-ads |
| E3 | Quantos clientes pediram mais de uma vez no mês | % ou número | followup |
| E4 | Combos, bebidas, sobremesas e adicionais: quais existem, preço e margem | Lista | marketing-strategist |
| E5 | Percentual de pedidos com bebida, sobremesa ou adicional | % | marketing-strategist |
| E6 | Pessoas que pedem cardápio ou iniciam pedido e somem | Estimativa | followup |
| E7 | Entrega: própria, terceirizada ou do marketplace; custo por pedido | R$ | marketing-strategist |
| E8 | Promoções e datas que já funcionaram | Texto | meta-ads |

### Provedor de internet (piloto B, a detalhar)
Cobertura por bairro/CEP, capacidade de instalação por semana, planos e preços, churn, processo de consulta de viabilidade.

## Bloco F — Metas e prioridades
| # | Pergunta | Formato | Usado por |
|---|---|---|---|
| F1 | Qual o maior problema hoje, nas palavras do dono? | Texto | growth-orchestrator |
| F2 | Como o dono vai saber, em 90 dias, que o trabalho valeu a pena? | Texto e número | growth-orchestrator |
| F3 | Ordem de prioridade entre: mais vendas, ticket maior, mais recompra, menos dependência de intermediários | Ordenar | marketing-strategist |
