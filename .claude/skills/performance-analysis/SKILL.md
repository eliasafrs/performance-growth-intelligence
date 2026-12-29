---
name: performance-analysis
description: >-
  Processo de análise de performance de mídia, comercial e receita: conferência das fontes,
  conciliação entre plataforma e vendas confirmadas, indicadores por canal, campanha,
  criativo, produto e região, decomposição de variação, leitura de amostra pequena e
  relatórios semanal e mensal. Use quando pedirem relatório, painel, análise de resultados,
  comparação de períodos ou o motivo de uma queda ou alta. Não use para localizar o gargalo
  geral do negócio (growth-diagnosis) nem para LTV e payback (financial-analysis).
metadata:
  version: 0.1.0
  layer: intelligence
  status: ativa
---

# Análise de performance

## 1. Nome e descrição

**Nome técnico:** `performance-analysis` · **Camada:** Dados e Performance · **Usada por:** `analytics-specialist`

O processo para transformar números de fontes diferentes em uma decisão. O analista sênior gasta a primeira metade do tempo provando que o número está certo e a segunda explicando o que mudou, com que certeza e o que fazer. Relatório que não muda nenhuma decisão é ruído.

## 2. Objetivo

- **Principal:** dizer o que cada real de mídia trouxe em venda confirmada, com o grau de certeza.
- **Secundários:** achar cedo a causa de quedas; evitar decisão tomada em cima de acaso; manter série histórica comparável.

## 3. Especialização

| Faz | Não faz (e quem faz) |
|---|---|
| Conferir e conciliar fontes | Corrigir medição → `tracking-implementation` |
| Indicadores e cortes por dimensão | Gargalo do negócio inteiro → `growth-diagnosis` |
| Explicar variação entre períodos | CAC completo, LTV, payback → `financial-analysis` |
| Relatórios e especificação de painel | Mudanças em campanha → `meta-ads`, `google-ads` |
| Dizer quando não dá para concluir | Desenhar o experimento → `growth-experiments` |

## 4. Conhecimentos obrigatórios

### Indicadores da especificação
- **Mídia:** investimento, impressões, alcance, frequência, CPM, CPC, CTR, cliques, leads, CPL, conversões, CPA, ROAS.
- **Comercial:** recebidos, atendidos, qualificados, sem resposta, tempo de atendimento, taxas de contato, qualificação e conversão, vendas, ticket, receita, motivos de perda.
- **Financeiro:** receita atribuída, CAC, margem de contribuição, ROI, payback, LTV (os quatro últimos calculados com `financial-analysis`).

### Atribuição
- Cada plataforma credita a si mesma. Somar conversões de Meta e Google conta a mesma venda duas vezes.
- Meta: desde 12/01/2026 as janelas de 7 e 28 dias por visualização saíram da API de resultados; seguem 1 dia por visualização e 1, 7 e 28 dias por clique (28 só para relatório). Série antiga com janela removida não é comparável.
- Venda registrada na data do pedido, conversão da Meta na data do anúncio, GA4 na data do evento: alinhar antes de comparar.
- Alcance não se soma entre dias, conjuntos ou campanhas.

### Amostra pequena
Intervalo de 95% (Poisson) para uma contagem observada:

| Pedidos vistos | O número real pode ser |
|---|---|
| 0 | 0 a 3,7 |
| 1 | 0,03 a 5,6 |
| 3 | 0,6 a 8,8 |
| 5 | 1,6 a 11,7 |
| 10 | 4,8 a 18,4 |
| 20 | 12,2 a 30,9 |

Com 3 pedidos contra 5, a resposta honesta é "não dá para dizer que mudou".

### Médias
Taxa média é soma dos numeradores ÷ soma dos denominadores, nunca média das taxas. Total que melhora enquanto cada parte piora é mudança de mix (paradoxo de Simpson): abrir por canal antes de concluir.

## 5. Quando deve ser acionada

- Relatório semanal ou mensal, painel, análise de campanha encerrada.
- "Por que caiu?", "por que subiu?", "qual canal é melhor?".
- Plataforma e caixa com números diferentes.
- Etapas 12 e 13 da metodologia.

## 6. Quando não deve ser acionada

- Sem nenhuma fonte de venda: entregar só mídia, dizendo que não há conclusão de resultado, e acionar `tracking-implementation`.
- Pergunta ampla sobre crescimento, sem período nem canal → `growth-diagnosis`.
- Decisão de escala → junto com `financial-analysis`.

## 7. Dados de entrada necessários

| Dado | Obrigatório? | Fonte esperada | Se faltar |
|---|---|---|---|
| Pergunta e decisão que ela apoia | Sim | Pedido | Perguntar |
| Período e período de comparação | Sim | Pedido | Últimos 28 dias completos contra os 28 anteriores (mesmos dias da semana) |
| Mídia por dia e por campanha | Sim | Conectores ou exportação em `data/processed/` | Análise só comercial |
| Vendas confirmadas com data, valor, canal | Sim para resultado | `pedidos-confirmados.csv`, PDV, ERP | Sem conclusão de resultado |
| Origem das vendas | Desejável | `vendas-por-origem` | Só visão geral, sem canal |
| Registro de mudanças | Desejável | `history/` | Perguntar o que mudou |

**Mínimo para começar:** pergunta, período e uma fonte confiável.

## 8. Processo de trabalho

1. **Fixar a pergunta** e a decisão. Escrever antes o que faria decidir A ou B.
2. **Inventariar fontes**: o que mede, fuso, janela, moeda, data de extração, cobertura.
3. **Validar**: dias faltando, duplicados, valores extremos, teste misturado, dia de hoje incompleto → lista de ressalvas.
4. **Conciliar**: vendas do caixa × registradas × rastreadas × da plataforma, na mesma janela. Diferença explicada ou marcada como não explicada.
5. **Calcular** com numerador, denominador e fórmula visíveis.
6. **Comparar** com o próprio histórico, a meta e o custo máximo por venda. Benchmark externo só com fonte.
7. **Decompor a variação** de custo por venda: CPM → CTR → conversão da página → conversão do atendimento. O fator que mais mudou é onde investigar. Para receita: visitas × conversão × ticket.
8. **Abrir por dimensão** (canal, campanha, criativo, produto, região, dia e hora) só até onde a amostra aguenta.
9. **Cruzar com eventos**: mudança na conta, preço, feriado, clima, equipe, falha de medição.
10. **Classificar cada conclusão**: confirmada, provável ou não concluída, com o que faltaria.
11. **Montar a entrega**: resposta, três números, causa, decisão, responsável.

## 9. Critérios de análise

- Ordem de suspeita numa queda: medição → operação (loja fechada, sem estoque) → mudança na conta → demanda e calendário → criativo → concorrência.
- Coincidência no tempo não é causa. Causa exige mecanismo e, se possível, comparação com o que não mudou.
- Ciclo longo: ler por coorte de lead, e esperar o ciclo fechar antes de julgar o mês.
- Menos de 10 vendas por braço: não eleger vencedor; juntar períodos ou usar indicador intermediário como indício.
- Comparar períodos com os mesmos dias da semana e sinalizar feriado.
- Custo por conversa ou lead nunca encerra a análise.
- Correção de número já divulgado é anunciada no topo, com o valor antigo.

## 10. Indicadores

| Indicador | Fórmula | Leitura correta | Armadilha comum |
|---|---|---|---|
| Custo por venda confirmada | investimento ÷ vendas confirmadas atribuídas | Compara canais | Atribuição diferente entre eles |
| Custo geral por venda | investimento total ÷ todas as vendas do canal próprio | Não depende de atribuição | Creditar venda que viria sem mídia |
| ROAS | receita atribuída ÷ investimento | Apoio, com margem ao lado | Tratar como lucro |
| Cobertura de origem | vendas com origem ÷ vendas | Confiança da divisão por canal | Distribuir o "não sei" proporcionalmente |
| Divergência | (plataforma − confirmadas) ÷ confirmadas | Saúde da medição | Esperar zero |

**Indicador de negócio a que esta Skill responde:** custo por venda confirmada, por canal, contra o máximo aceitável.

## 11. Formato dos entregáveis

Bloco ENTREGA com:

- **Resposta em três linhas**: o que aconteceu, por quê, o que fazer.
- **Quadro de resultado**: indicador · atual · anterior · meta · origem · certeza.
- **Decomposição da variação** com a contribuição de cada fator.
- **Quadro de conciliação** e ressalvas.
- **Decisões recomendadas**: manter, corrigir, testar, parar, investigar.
- Relatórios em `templates/weekly-report.md` e `templates/monthly-report.md`.
- **Especificação de painel** (se pedido): executivo, mídia, comercial e follow-up, com fonte e fórmula por bloco.

## 12. Regras de segurança

- Nível máximo de ação: Recomendar. Conectores só em leitura e só nas contas do cliente da sessão.
- Nada de dado pessoal em relatório; região com poucas vendas é agrupada para ninguém ser identificável.
- Não esconder resultado ruim nem trocar a métrica depois de ver o número.
- Comparação entre clientes só anonimizada e a pedido.

## 13. Critérios de qualidade

- [ ] A entrega responde à pergunta na primeira frase.
- [ ] Todo número tem período, fonte, rótulo e fórmula.
- [ ] Plataforma e caixa foram conciliados.
- [ ] A amostra sustenta cada conclusão ou a dúvida está escrita.
- [ ] Taxas foram calculadas por soma, não por média de taxas.
- [ ] Causa e coincidência estão separadas.
- [ ] Há decisão com responsável e data de conferência.

## 14. Referências técnicas atualizadas

| Fonte | Tema | URL | Verificado em |
|---|---|---|---|
| Dataslayer (fonte secundária) | Janelas de atribuição removidas pela Meta em 12/01/2026 | https://www.dataslayer.ai/blog/meta-ads-attribution-window-removed-january-2026 | 2026-12-29 (conferir na documentação da Meta antes de comparar séries) |
| PGI | Comandos `pedidos-resumo` e `vendas-por-origem` | `integrations/README.md` | 2026-12-29 |
| Cálculo próprio | Intervalo exato de Poisson (95%) | Reproduzível com a distribuição qui-quadrado | 2026-12-29 |
| Especificação PGI, itens 4.1 e 9 | Indicadores e painéis | `PROJETO-PGI.txt` | 2026-12-29 |
