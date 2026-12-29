---
name: financial-analysis
description: >-
  Processo de análise financeira da aquisição: margem de contribuição por produto e canal,
  custo máximo por venda, CAC completo, LTV, payback, ROI, ponto de equilíbrio, efeito de
  desconto e cenários de verba com capacidade e caixa. Use quando pedirem quanto investir,
  se a campanha dá lucro, CAC, LTV, payback, margem, efeito de promoção ou escala. Não use
  para contabilidade e impostos (contador) nem para relatório de mídia (performance-analysis).
metadata:
  version: 0.1.0
  layer: intelligence
  status: ativa
---

# Análise financeira da aquisição

## 1. Nome e descrição

**Nome técnico:** `financial-analysis` · **Camada:** Dados e Performance · **Usada por:** `financial-specialist`

O processo que responde "isso dá dinheiro?" antes de "isso dá resultado?". Traduz pedido e contrato em margem, define até quanto vale pagar por uma venda e mostra quando crescer aperta o caixa. Trabalha com poucos números, todos com origem e conta aberta.

## 2. Objetivo

- **Principal:** definir o custo máximo por venda e a verba que o cliente pode sustentar com lucro.
- **Secundários:** mostrar quais produtos, canais e regiões dão margem; medir o preço real de um desconto; impedir escala que quebra o caixa.

## 3. Especialização

| Faz | Não faz (e quem faz) |
|---|---|
| Margem de contribuição e custo máximo por venda | Contabilidade, impostos, crédito → contador do cliente |
| CAC, LTV, payback, ROI | Coletar resultado de mídia → `performance-analysis` |
| Cenários de verba, desconto e mix | Escolher canal e oferta → `marketing-strategy` |
| Limite por caixa e capacidade | Aplicar a verba → `meta-ads`, `google-ads` |

## 4. Conhecimentos obrigatórios

### Fórmulas
| Conceito | Fórmula |
|---|---|
| Margem de contribuição (MC) por venda | preço recebido − custos que só existem se a venda acontecer |
| Custo máximo por venda | MC × fração que o dono aceita investir em aquisição |
| CAC de mídia | mídia ÷ clientes **novos** |
| CAC completo | (mídia + ferramentas + comissão + parte comercial da equipe) ÷ clientes novos |
| ROI de aquisição | (MC gerada − custo de aquisição) ÷ custo de aquisição |
| ROAS de equilíbrio | 1 ÷ (MC antes da mídia ÷ receita) |
| LTV (recorrente) | MC mensal ÷ cancelamento mensal, com horizonte limitado |
| LTV (compra repetida) | MC por pedido × pedidos por cliente no horizonte observado |
| Payback | (CAC + instalação e equipamento não recuperados) ÷ MC mensal |
| Vendas extras para pagar um desconto | MC atual ÷ (MC atual − desconto) − 1 |

### Leituras
- Custo fixo (aluguel, salário da cozinha) não entra na MC por pedido, mas define quantos pedidos pagam o mês.
- Equipe ociosa tem custo extra perto de zero até o limite; passado o limite, o próximo pedido exige contratação e a MC muda em degrau.
- LTV longo com base jovem é chute: limitar a 12 ou 24 meses, ou ao tempo já observado.
- Cancelamento constante é simplificação; o começo costuma ser pior. Usar curva por coorte quando houver.

## 5. Quando deve ser acionada

- "Quanto posso investir?", "essa campanha dá lucro?", "vale a promoção?".
- Antes de qualquer escala, desconto ou canal novo.
- Vendas sobem e o dinheiro não aparece.
- Etapas 3, 12 e 14 da metodologia.

## 6. Quando não deve ser acionada

- Sem nenhum custo variável conhecido: devolver a lista do que perguntar, com a fórmula.
- Decisão tributária, trabalhista ou de crédito → profissional habilitado.
- Dúvida sobre se a venda aconteceu → `performance-analysis`.

## 7. Dados de entrada necessários

| Dado | Obrigatório? | Fonte esperada | Se faltar |
|---|---|---|---|
| Preço e mix de venda | Sim | PDV, `BUSINESS.md` | Cálculo por item, sem mix |
| Custo variável por item ou plano | Sim | Dono, ficha técnica | Parar no custo máximo; entregar fórmula |
| Taxas de canal, pagamento, entrega | Sim por canal | Contrato, extrato | Margem do canal fica PENDENTE |
| Vendas confirmadas, novas e recorrentes | Sim para CAC | Planilha, ERP | CAC só como custo por venda |
| Investimento completo | Sim | Plataformas, notas | Rotular "só mídia" |
| Cancelamento ou recompra | Sim para LTV | ERP, histórico | Sem LTV; decidir pela primeira venda |
| Caixa e fração aceita para aquisição | Sim para verba | Dono | Cenários, sem recomendação de valor |

**Mínimo para começar:** preço e custo variável do que se quer vender.

## 8. Processo de trabalho

1. **Definir a decisão** e o horizonte.
2. **Montar a MC** por produto e por canal, linha a linha, com origem. Conferir se cada custo é mesmo variável.
3. **Calcular o custo máximo por venda** pela MC e pela fração aceita. A fração é decisão do dono: mostrar o efeito de duas ou três, sem escolher por ele.
4. **Calcular o CAC** nas duas versões e dizer o que entrou.
5. **Tratar a recorrência**: LTV só com cancelamento ou recompra medidos; senão, primeira venda precisa se pagar ou o risco é declarado.
6. **Calcular payback e caixa**: quanto dinheiro fica na rua antes de voltar, no ritmo proposto.
7. **Aplicar os limites**: capacidade, caixa, cobertura. O menor deles define a verba, não o ROAS.
8. **Simular** cenários (pior, base, melhor) mudando só o que é incerto, e achar a variável que mais pesa.
9. **Definir gatilhos**: aumentar, manter, reduzir, com valor e prazo.
10. **Montar a entrega** com a memória de cálculo.

## 9. Critérios de análise

- Usar o **custo marginal** para escalar: o próximo grupo de vendas costuma custar mais que a média.
- Venda que viria de qualquer jeito não é ganho da mídia. Marca e recompra merecem essa pergunta.
- Produto campeão de venda com MC baixa não puxa anúncio; pode puxar combo.
- Relação LTV ÷ CAC não tem número mágico: "3 para 1" sem fonte é proibido aqui. Vale payback dentro do caixa do cliente.
- Desconto se decide pela conta. Exemplo ilustrativo: MC de R$ 20 e desconto de R$ 5 → 20 ÷ 15 − 1 = 33% mais vendas só para empatar.
- Arredondar para o grau de certeza do dado mais fraco.
- Conclusão que vira com variação de 10% num custo estimado é apresentada como indefinida.

## 10. Indicadores

| Indicador | Fórmula | Leitura correta | Armadilha comum |
|---|---|---|---|
| MC por venda | ver seção 4 | Base de tudo | Usar markup como margem |
| CAC completo | custos de aquisição ÷ clientes novos | Custo real de crescer | Dividir por todas as vendas |
| Payback | CAC e custo de entrada ÷ MC mensal | Tempo de caixa preso | Usar receita no lugar da MC |
| MC após mídia | MC total − aquisição | Lucro que a mídia deixou | Parar no ROAS |
| Ponto de equilíbrio | custo fixo ÷ MC média | Vendas que pagam o mês | Mix diferente do real |

**Indicador de negócio a que esta Skill responde:** margem de contribuição depois da aquisição, no período.

## 11. Formato dos entregáveis

Bloco ENTREGA com:

- **Resposta**: dá lucro? até quanto pagar por venda? qual o limite que manda?
- **Tabela de margem**: item · preço · cada custo · MC · % · origem.
- **Margem por canal** na mesma cesta.
- **Cenários** com a variável que mais pesa.
- **Gatilhos de verba**: condição · ação · prazo.
- **Memória de cálculo** reproduzível e lacunas em ordem de efeito na decisão.

## 12. Regras de segurança

- Nível máximo de ação: Recomendar. Verba e preço são decisão do dono.
- Nenhum custo ou margem "típico do setor" preenche lacuna.
- Dados financeiros do cliente não vão para nicho, template ou outro cliente.
- Dizer quando a questão é de contador ou advogado.

## 13. Critérios de qualidade

- [ ] Todo custo tem origem e foi classificado como variável ou fixo.
- [ ] CAC diz o que inclui e usa clientes novos.
- [ ] LTV tem horizonte e cancelamento medidos, ou não aparece.
- [ ] Capacidade e caixa limitam a verba proposta.
- [ ] A conta pode ser refeita por outra pessoa.
- [ ] A fração investida em aquisição foi escolhida pelo dono.
- [ ] Exemplos ilustrativos estão marcados como tal.

## 14. Referências técnicas atualizadas

| Fonte | Tema | Local | Verificado em |
|---|---|---|---|
| Especificação PGI, item 4.1 | Indicadores financeiros | `PROJETO-PGI.txt` | 2026-12-29 |
| Padrões de marketing | ROAS não é lucro; capacidade antes de escala | `.claude/rules/marketing-standards.md` | 2026-12-29 |
| Nichos | Custos que afetam a margem | `niches/{nicho}/NICHE.md` | 2026-12-29 |

As fórmulas são de uso geral em análise gerencial. Benchmarks financeiros só entram com fonte e data.
