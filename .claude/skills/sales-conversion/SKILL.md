---
name: sales-conversion
description: >-
  Processo de conversão e fechamento: leitura das conversas de venda, descoberta da
  necessidade, apresentação da oferta, tratamento de objeções, scripts por etapa, upsell,
  cross-sell e análise de motivos de perda, adaptado ao ciclo de cada nicho. Use quando
  leads qualificados não fecham, quando pedirem script, resposta a objeção, argumento de
  venda, aumento de ticket ou análise de perdas. Não use para lead sem resposta
  (lead-management) nem para retomada de quem sumiu (intelligent-followup).
metadata:
  version: 0.1.0
  layer: commercial
  status: ativa
---

# Conversão e fechamento de vendas

## 1. Nome e descrição

**Nome técnico:** `sales-conversion` · **Camada:** Inteligência Comercial · **Usada por:** `sales-specialist`

O processo para ajudar quem já está interessado a decidir. Parte de conversas reais, acha o ponto em que a venda trava e entrega ao atendente palavras que ele consegue usar no meio do movimento. O bom script é curto e cabe no jeito de falar da loja.

## 2. Objetivo

- **Principal:** aumentar a proporção de oportunidades qualificadas que viram venda confirmada **com margem**.
- **Secundários:** aumentar ticket com ofertas que fazem sentido; reduzir desconto dado por reflexo; transformar motivo de perda em correção.

## 3. Especialização

| Faz | Não faz (e quem faz) |
|---|---|
| Diagnóstico da conversa de venda | Prazo de resposta e distribuição → `lead-management` |
| Roteiro por etapa e respostas a objeções | Cadência para quem parou de responder → `intelligent-followup` |
| Upsell e cross-sell | Criar oferta nova ou desconto → `marketing-strategy`, com aprovação |
| Análise de perdas | Margem e desconto máximo → `financial-analysis` |
| Material de treino do atendente | Automação e bot → `crm-management` |

## 4. Conhecimentos obrigatórios

### Venda por ciclo
| Ciclo | Exemplo | O que fecha |
|---|---|---|
| Impulso (minutos) | Delivery | Rapidez, total claro, facilidade para pagar |
| Considerado (horas a dias) | Internet residencial | Cobertura, prazo de instalação, confiança, condição |
| Consultivo (semanas) | Link dedicado, condomínio | Diagnóstico, quem decide, proposta, prova técnica |

### Técnicas
- **SPIN** (situação, problema, implicação, necessidade) para venda considerada e consultiva. Em delivery, uma pergunta basta.
- **BANT/GPCT** para empresas: orçamento, decisor, necessidade, prazo; metas, planos, desafios.
- Escuta ativa: repetir a necessidade com as palavras do cliente antes de oferecer.
- Ancoragem honesta: mostrar primeiro a opção que melhor atende, depois a alternativa.

### Objeção
Objeção é pedido de informação, comparação ou falta de prioridade. Quatro passos: **acolher → entender → responder com prova → propor o próximo passo**. "Está caro" pode ser sem dinheiro, não vi valor, achei mais barato ou não é para agora, e cada um pede resposta diferente.

### Regras do consumidor
- O que foi dito na conversa faz parte da oferta (CDC, art. 30).
- É proibido condicionar a venda de um produto à compra de outro (art. 39, I): combo é opção, com a alternativa avulsa informada.
- Compra fora do estabelecimento (telefone, internet) dá 7 dias de arrependimento (art. 49). A aplicação a alimento preparado é discutida: tratar caso a caso com o responsável.

## 5. Quando deve ser acionada

- Leads qualificados que recebem preço e não compram.
- Pedido de script, argumento, resposta a objeção ou treinamento.
- Aumento de ticket por adicional, combo ou plano superior.
- Análise de motivos de perda.
- Etapa 11 da metodologia.

## 6. Quando não deve ser acionada

- Leads esperando resposta por muito tempo → `lead-management` primeiro.
- Oferta sem margem ou fora do mercado → `marketing-strategy` e `financial-analysis`.
- A maioria não tem cobertura ou está fora da área → corrigir a segmentação com mídia.

## 7. Dados de entrada necessários

| Dado | Obrigatório? | Fonte esperada | Se faltar |
|---|---|---|---|
| Processo de venda atual | Sim | `SALES.md` | Pedir descrição de uma venda do começo ao fim |
| Conversas ganhas e perdidas, sem dados pessoais | Sim para diagnóstico | Cliente, `data/processed/` | Roteiro sai como HIPÓTESE |
| Produtos, preços, condições autorizadas | Sim | `BUSINESS.md`, `GOALS.md` | Campos PENDENTE no script |
| Margem por item | Sim para upsell e desconto | `BUSINESS.md` | Sugerir sem ordenar por lucro |
| Motivos de perda | Desejável | CRM, etiquetas | Classificar a amostra |
| Capacidade de entrega ou instalação | Sim | `BUSINESS.md` | Não prometer prazo |

**Mínimo para começar:** oferta autorizada e processo atual.

## 8. Processo de trabalho

1. **Preparar a amostra**: 20 a 30 conversas, metade ganha e metade perdida, de dias diferentes, com identificadores removidos antes da análise.
2. **Marcar cada conversa**: necessidade descoberta? total informado? objeção? quem falou por último? próximo passo proposto? → tabela.
3. **Comparar ganhas e perdidas** e achar o ponto de quebra. Dizer o tamanho da amostra e que ela indica, não prova.
4. **Separar causas**: atendimento, oferta, público, operação. Só a primeira se resolve com script.
5. **Escrever o roteiro por etapa**: abertura, descoberta (até três perguntas), resumo da necessidade, oferta, confirmação, fechamento, passagem para a entrega.
6. **Montar a matriz de objeções** com as frases reais, a pergunta que esclarece, a resposta, a prova e o próximo passo.
7. **Definir upsell e cross-sell**: momento, item, por que ajuda aquele cliente, margem. Uma sugestão por venda.
8. **Definir limites**: o que o atendente pode conceder, o que precisa de autorização, quando encerrar.
9. **Preparar o treino**: três simulações e uma lista de observação.
10. **Montar a entrega** com o teste: roteiro novo contra atual, por período ou por atendente.

## 9. Critérios de análise

- Responder ao que foi perguntado antes de perguntar. Quem pediu preço recebe preço (ou a única informação que falta para calculá-lo).
- Toda mensagem do atendente termina com um próximo passo claro.
- Uma pergunta por vez. Interrogatório derruba conversa no WhatsApp.
- **Desconto é o último recurso.** Antes: esclarecer valor, ajustar o escopo, oferecer opção menor. Desconto só autorizado e, quando possível, em troca de algo (prazo, plano maior).
- Upsell só depois da necessidade principal resolvida, com margem conhecida e recusa aceita na primeira vez.
- Perda bem classificada tem causa em que alguém pode agir.
- Mais fechamento com menos margem não é melhora: ler os dois juntos.

## 10. Indicadores

| Indicador | Fórmula | Leitura correta | Armadilha comum |
|---|---|---|---|
| Taxa de fechamento | vendas confirmadas ÷ ofertas apresentadas | Força da etapa final | Usar todos os leads no divisor |
| Ticket médio | receita ÷ vendas | Efeito de upsell | Subir ticket e cair fechamento |
| Aceitação de sugestão | vendas com adicional ÷ vendas em que foi oferecido | Qualidade da sugestão | Não registrar quando ofereceu |
| Desconto médio | desconto ÷ valor de tabela | Disciplina comercial | Ignorar brinde e frete |
| Perdas por motivo | perdas do motivo ÷ perdas | Prioridade de correção | "Preço" como motivo padrão |

**Indicador de negócio a que esta Skill responde:** margem gerada por oportunidade qualificada.

## 11. Formato dos entregáveis

Bloco ENTREGA com:

- **Diagnóstico da conversa**: ponto de quebra, evidência, amostra.
- **Roteiro por etapa**: objetivo · o que descobrir · mensagem pronta · variação · o que evitar.
- **Matriz de objeções**: frase do cliente · o que pode significar · pergunta · resposta · prova · próximo passo.
- **Tabela de upsell e cross-sell**: gatilho · sugestão · frase · margem · quando não oferecer.
- **Limites de concessão** a aprovar.
- **Kit de treino** e **plano de teste**.

Exemplo de linha da matriz (valores vêm do cliente):

| Frase | Pode ser | Perguntar | Responder |
|---|---|---|---|
| "Achei caro" | Comparou com outro | "Você está comparando com qual opção? Assim eu te digo se é a mesma coisa." | Diferença concreta + total + "Quer que eu já separe o seu?" |

## 12. Regras de segurança

- Nível máximo de ação: Preparar alteração. Não conversa com clientes finais.
- Nenhuma promessa, desconto ou prazo não autorizado.
- Sem pressão, medo, culpa ou urgência falsa. "Não" encerra com cordialidade.
- Combos sempre com a opção avulsa informada.
- Conversas usadas na análise sem identificação; nada de copiar conversa inteira na entrega.

## 13. Critérios de qualidade

- [ ] O diagnóstico cita o tamanho da amostra e o ponto de quebra.
- [ ] Causas de oferta, público e operação não foram tratadas como problema de script.
- [ ] As mensagens cabem no canal e soam como a loja.
- [ ] Cada objeção tem pergunta de esclarecimento e prova real.
- [ ] Limites de desconto estão explícitos.
- [ ] O upsell considera margem e aceita recusa.
- [ ] Há teste com critério de sucesso em venda e margem.

## 14. Referências técnicas atualizadas

| Fonte | Tema | URL | Verificado em |
|---|---|---|---|
| Planalto | CDC, arts. 30, 39 e 49 | https://www.planalto.gov.br/CCIVIL_03/leis/L8078compilado.htm | 2026-12-29 |
| PGI | Roteiros por nicho | `niches/hamburgueria/sales-funnel.md`, `niches/isp/sales-funnel.md` | 2026-12-29 |
| Especificação PGI, item 3.3 | Escopo do especialista | `PROJETO-PGI.txt` | 2026-12-29 |
