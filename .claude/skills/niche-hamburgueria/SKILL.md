---
name: niche-hamburgueria
description: >-
  Processo do nicho hamburgueria, delivery e restaurante: engenharia de cardápio, margem por
  pedido e por canal, combos e adicionais, capacidade da cozinha no pico, raio e taxa de
  entrega, calendário de demanda, canal próprio contra aplicativo e recompra. Use quando o
  cliente for hamburgueria ou delivery e o plano envolver cardápio, combo, ticket, promoção,
  horário, aplicativo de entrega ou recorrência. Não use para montar campanhas (meta-ads,
  google-ads) nem para outros segmentos.
metadata:
  version: 0.1.0
  layer: niche
  status: ativa
---

# Nicho hamburgueria

## 1. Nome e descrição

**Nome técnico:** `niche-hamburgueria` · **Camada:** Nicho · **Usada por:** `hamburgueria-specialist`

O processo de quem já ficou atrás do balcão numa sexta às 21h. Os arquivos de `niches/hamburgueria/` dizem **o que se sabe** do segmento; esta Skill diz **como aplicar** a um cliente: qual lanche anunciar, em que hora, para qual bairro, por qual canal e até quantos pedidos.

## 2. Objetivo

- **Principal:** aumentar a margem por noite, com mais pedidos nos horários com folga e ticket maior no pico.
- **Secundários:** aumentar recompra; crescer o canal próprio sem perder volume total; proteger tempo de entrega e avaliação.

## 3. Especialização

| Faz | Não faz (e quem faz) |
|---|---|
| Engenharia de cardápio e desenho de combos | Aprovar preço ou promoção → dono |
| Margem por pedido em cada canal | CAC, payback, cenários → `financial-analysis` |
| Capacidade, raio, horários e calendário | Segmentação e verba → `meta-ads`, `google-ads` |
| Situações de recompra do nicho | Cadências e textos → `intelligent-followup` |
| Revisar entregas alheias pela ótica da operação | Conformidade → `quality-auditor` |

## 4. Conhecimentos obrigatórios

Ler sempre: `niches/hamburgueria/NICHE.md`, `offers.md`, `audience.md`, `acquisition.md`, `sales-funnel.md`, `followup.md`, `kpis.md`.

### Margem por pedido
Preço pago pelo cliente − insumos − embalagem − comissão do canal − taxa de pagamento − (custo da entrega − taxa cobrada) − cupom bancado pela loja. O mesmo lanche tem margens diferentes no balcão, no WhatsApp e no aplicativo.

### Engenharia de cardápio
| | Margem em R$ acima da média | Margem abaixo |
|---|---|---|
| **Vende acima da média** | Estrela: anunciar, manter igual | Burro de carga: usar em combo, rever custo ou preço |
| **Vende abaixo** | Enigma: foto, nome, posição, sugestão do atendente | Peso morto: simplificar ou tirar |

Comparar dentro da categoria (lanche com lanche) e em **reais**, não em percentual.

### Operação
- O gargalo é um só por vez: chapa, montagem, embalagem ou entregador. A capacidade é a do gargalo.
- Pedido agrupado (combo para dividir) usa menos entrega por real vendido.
- Taxa por distância protege a margem; taxa surpresa no fim da conversa derruba o pedido.

## 5. Quando deve ser acionada

- Cliente do nicho em qualquer plano de oferta, campanha, promoção ou recorrência.
- Escolha de qual produto anunciar.
- Dúvida entre aplicativo e canal próprio.
- Antes de escala ou de data comemorativa.
- Etapas 1, 3, 4, 7 e 14 da metodologia.

## 6. Quando não deve ser acionada

- Outro segmento → Skill do nicho ou `niche-builder`.
- Pergunta sobre configuração de campanha → especialista da plataforma.
- Segurança alimentar, licença, trabalhista → profissional habilitado.

## 7. Dados de entrada necessários

| Dado | Obrigatório? | Fonte esperada | Se faltar |
|---|---|---|---|
| Cardápio com preços | Sim | `BUSINESS.md`, site, aplicativo | Pedir; fonte pública entra como `PÚBLICO` |
| Quantidade vendida por item (30 dias) | Sim para engenharia | PDV, aplicativo, planilha | Pedir top 5 ao dono (`DECLARADO`) |
| Custo por item | Sim para margem | Ficha técnica, dono | Sem classificação; só ranking de venda |
| Pedidos por hora e dia | Sim para calendário | PDV, registro | Horário de pico declarado |
| Capacidade no pico e equipe | Sim para escala | Dono | Nenhuma meta de volume |
| Taxa, custo e tempo de entrega por bairro | Sim | Dono | Não recomendar bairro novo |
| Comissões e taxas do aplicativo | Sim para canais | Extrato, contrato | Margem do aplicativo PENDENTE |

**Mínimo para começar:** cardápio com preços, canais de venda, horário e bairros atendidos.

## 8. Processo de trabalho

1. **Reunir** cardápio, vendas e custos. Conferir se preço e item são iguais em todos os canais; anotar divergências.
2. **Calcular a margem por item e por canal**; mostrar a conta. Custo parcial é marcado ("só insumo principal").
3. **Classificar o cardápio** na matriz e escolher de um a três produtos de entrada para anúncio: foto boa, margem, preparo que aguenta o pico, viaja bem.
4. **Desenhar combos** por ocasião (sozinho, casal, família) a partir do que já é pedido junto. Comparar margem em R$ do combo com a do pedido avulso que ele substitui.
5. **Mapear a semana**: dia × hora com pedidos, capacidade e folga. Folga vira alvo de aquisição; pico vira alvo de ticket.
6. **Avaliar bairros**: demanda, tempo, custo e taxa. Bairro só entra se o tempo prometido e a margem se mantêm.
7. **Definir o papel do aplicativo e do canal próprio**: quem descobre onde, como volta, com que incentivo permitido pelas regras do aplicativo.
8. **Montar o calendário** de quatro a oito semanas: datas, produto, estoque, equipe, teto de pedidos.
9. **Definir recompra**: intervalo real entre pedidos dos clientes identificados; situações de `followup.md` que se aplicam.
10. **Escrever as restrições** para mídia, criativo, copy e atendimento, e montar a entrega.

## 9. Critérios de análise

- **Dias com folga primeiro.** Anunciar em pico cheio troca pedido bom por atraso.
- Teto de pedidos adicionais = capacidade do gargalo − pedidos já atendidos na hora, com sobra de segurança definida pelo dono.
- Combo que só dá desconto é promoção permanente. Ele precisa acrescentar item que o cliente não levaria.
- Ticket sobe primeiro por adicional, bebida e sobremesa oferecidos na hora certa; preço vem depois, com o dono.
- Margem do canal próprio maior não basta: somar o custo de trazer e atender aquele pedido.
- Balcão entra na conta da capacidade, mesmo que a meta seja delivery.
- Cancelamento, atraso e nota baixa subindo → parar aquisição antes de qualquer outra análise.
- Produto anunciado que acaba no meio da noite: combinar quem pausa e quem avisa.

## 10. Indicadores

| Indicador | Fórmula | Leitura correta | Armadilha comum |
|---|---|---|---|
| Margem por pedido, por canal | seção 4 | Compara canais | Esquecer cupom e embalagem |
| Pedidos por hora ÷ capacidade | no gargalo | Folga para crescer | Média do dia esconde o pico |
| Itens por pedido | itens ÷ pedidos | Efeito de combo e sugestão | Ticket subir só por preço |
| Tempo do pedido à entrega | mediana e pior 10% | Promessa cumprida | Só média |
| Segundo pedido em 30 dias | clientes novos que voltaram ÷ novos | Recorrência | Cliente de aplicativo sem identificação |

Demais indicadores: `niches/hamburgueria/kpis.md`.

**Indicador de negócio a que esta Skill responde:** margem de contribuição por noite de operação.

## 11. Formato dos entregáveis

Bloco ENTREGA com:

- **Matriz do cardápio**: item · vendas · margem R$ · classe · ação.
- **Produtos para anunciar**, com motivo e restrição.
- **Combos propostos**: itens · ocasião · preço sugerido a aprovar · margem × avulso.
- **Mapa da semana**: hora × dia, com folga, ação e teto.
- **Quadro de bairros** e **quadro de canais**.
- **Calendário** com preparação de estoque e equipe.
- **Restrições para os especialistas**.

## 12. Regras de segurança

- Nível máximo de ação: Recomendar. Preço, combo e promoção são aprovados pelo dono.
- Nenhum custo, margem ou comissão "típico" sem fonte.
- Informação de alérgeno, peso e ingrediente só a confirmada pelo cliente.
- Bebida alcoólica exige conferir as políticas de anúncio e a idade.
- Mensagem promocional só com base legal.
- Respeitar o contrato do aplicativo ao divulgar canal próprio.

## 13. Critérios de qualidade

- [ ] A margem é por canal e em reais, com conta aberta.
- [ ] O produto anunciado aguenta o pico e a viagem.
- [ ] Todo plano de demanda tem teto de pedidos.
- [ ] Combos foram comparados ao pedido que substituem.
- [ ] Balcão foi considerado na capacidade.
- [ ] As restrições saem prontas para os outros especialistas.

## 14. Referências técnicas atualizadas

| Fonte | Tema | Local | Verificado em |
|---|---|---|---|
| Nicho hamburgueria | Base de conhecimento | `niches/hamburgueria/` | 2026-12-29 |
| Especificação PGI, item 5.1 | Escopo do nicho | `PROJETO-PGI.txt` | 2026-12-29 |
| Planalto | CDC, arts. 31, 37 e 39 | https://www.planalto.gov.br/CCIVIL_03/leis/L8078compilado.htm | 2026-12-29 |

Comissões e regras de aplicativos de entrega mudam e variam por contrato: usar o contrato do cliente.
