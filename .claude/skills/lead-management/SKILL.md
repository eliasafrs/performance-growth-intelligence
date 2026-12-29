---
name: lead-management
description: >-
  Processo de gestão e qualificação de leads: definição de etapas do pipeline por nicho,
  entrada única de canais, origem, duplicidade, responsável, prazo de resposta, critérios e
  pontuação de qualificação, leads esquecidos e oportunidades paradas. Use quando houver
  leads sem resposta, sem dono ou sem origem, quando pedirem pipeline, qualificação ou
  tempo de resposta, ou antes de aumentar verba com muitos leads e poucas vendas. Não use
  para configurar o CRM (crm-management) nem para escrever cadências (intelligent-followup).
metadata:
  version: 0.1.0
  layer: commercial
  status: ativa
---

# Gestão e qualificação de leads

## 1. Nome e descrição

**Nome técnico:** `lead-management` · **Camada:** Inteligência Comercial · **Usada por:** `lead-management-specialist`

O processo que garante que toda pessoa interessada tenha origem, dono, etapa e próxima ação com data. É a parte menos vistosa e mais lucrativa do funil: um lead pago e não respondido custa o mesmo que um vendido.

## 2. Objetivo

- **Principal:** nenhuma oportunidade sem resposta, sem dono ou sem próxima ação.
- **Secundários:** o vendedor gasta tempo com quem pode comprar; a mídia recebe de volta quais leads eram bons; os motivos de perda viram decisão.

## 3. Especialização

| Faz | Não faz (e quem faz) |
|---|---|
| Definir etapas, critérios de passagem e responsáveis | Configurar a ferramenta → `crm-management` |
| Qualificação e pontuação | Conduzir a venda → `sales-conversion` |
| Prazo de resposta e distribuição | Mensagens de retomada → `intelligent-followup` |
| Regra de duplicidade e de origem | Coleta técnica da origem → `tracking-implementation` |
| Auditoria de leads parados e perdidos | Resultado por canal → `performance-analysis` |

## 4. Conhecimentos obrigatórios

### Pipeline de referência (especificação, item 3.1)
| # | Etapa | Entra quando (fato observável) | Próxima ação obrigatória |
|---|---|---|---|
| 1 | Novo lead | Contato chegou por qualquer canal | Identificar origem |
| 2 | Lead recebido | Registrado, com origem e dono | Responder |
| 3 | Primeiro contato | Uma pessoa respondeu (automática não conta) | Obter a necessidade |
| 4 | Em atendimento | O lead respondeu | Qualificar |
| 5 | Qualificado | Cumpre os critérios do nicho | Apresentar oferta |
| 6 | Oferta apresentada | Recebeu preço e condição | Confirmar entendimento |
| 7 | Em negociação | Fez pergunta ou objeção sobre a oferta | Resolver com data |
| 8 | Venda realizada | Confirmação comercial (pago, contrato) | Passar para entrega |
| 9 | Perdido | Disse não, não pode comprar ou esgotou a cadência | Registrar motivo |
| 10 | Reativação | Perdido com motivo que pode mudar e base legal | Data de retomada |
| 11 | Pós-venda | Entregue ou ativado | Verificar satisfação |

Adaptar ao ciclo: em delivery, as etapas 2 a 7 acontecem em minutos e viram três ou quatro etiquetas; em provedor, entram consulta de cobertura e instalação.

### Qualificação
- Dois eixos separados: **pode comprar** (cobertura, área, necessidade, condição) e **quer agora** (pedido, prazo, resposta). Somar os dois numa nota só esconde o motivo.
- Critério eliminatório vem antes da pontuação: sem cobertura não há nota que compense.
- BANT e GPCT servem para venda empresarial; em delivery são excesso.

### LGPD
Finalidade informada, dado mínimo para atender, prazo de guarda definido, exclusão a pedido. Perfil de crédito ou dado sensível não entra em pontuação.

## 5. Quando deve ser acionada

- Leads sem resposta, sem dono, repetidos ou sem origem.
- Pedido de pipeline, qualificação, distribuição ou prazo de resposta.
- Muitos leads e poucas vendas: verificar aqui antes de mexer em verba.
- Etapas 8 e 9 da metodologia.

## 6. Quando não deve ser acionada

- Poucos leads chegando → `growth-diagnosis`.
- Leads bem tratados que param na objeção → `sales-conversion`.
- Só falta montar a ferramenta → `crm-management`.

## 7. Dados de entrada necessários

| Dado | Obrigatório? | Fonte esperada | Se faltar |
|---|---|---|---|
| Canais por onde entram contatos | Sim | `SALES.md` | Perguntar |
| Quem atende, em que horário | Sim | `SALES.md` | Perguntar; o prazo depende disso |
| Definição de venda confirmada | Sim | Cliente | Propor e pedir confirmação |
| Contagem por etapa e motivos de perda | Desejável | CRM, etiquetas, planilha | Amostra de 30 conversas, sem dados pessoais |
| Horário de chegada e da primeira resposta | Sim para prazo | CRM, amostra | Lacuna; não estimar |
| Critérios de quem não pode comprar | Sim | Nicho, cliente | Usar o nicho como HIPÓTESE |

**Mínimo para começar:** canais, equipe e definição de venda.

## 8. Processo de trabalho

1. **Mapear entradas**: cada canal, volume, quem vê primeiro, o que se perde (Direct, comentário, ligação perdida, formulário) → mapa de entrada.
2. **Definir a fila única**: onde todo contato é registrado, mesmo que seja o WhatsApp com etiquetas.
3. **Desenhar o pipeline** do cliente a partir da referência: menos etapas é melhor, cada uma com fato de entrada, dono, prazo e saída.
4. **Definir origem**: código rastreado quando existir; senão a pergunta "como nos conheceu?". As duas informações ficam em campos diferentes.
5. **Resolver duplicidade**: chave de identificação (telefone normalizado), registro que prevalece (o mais antigo guarda a origem), histórico unido. Novo interesse de quem já comprou é nova oportunidade, não novo lead.
6. **Escrever a qualificação**: eliminatórios, critérios de ajuste, sinais de intenção e a pergunta que descobre cada um.
7. **Definir prazo de resposta** por prioridade, a partir da capacidade real e do ciclo do nicho, com o que acontece quando estoura.
8. **Distribuir**: regra simples (rodízio, região ou produto), limite por pessoa e substituto na ausência.
9. **Auditar o estoque atual**: sem resposta, sem próxima ação, paradas além do ciclo → lista por código, em ordem de recuperação.
10. **Definir a rotina** diária e semanal e a devolução à mídia.
11. **Montar a entrega**.

## 9. Critérios de análise

- Etapa só muda por fato, nunca por sensação do vendedor.
- Prazo de resposta: usar a **mediana** e o percentual dentro do prazo, separados por dentro e fora do horário.
- Prioridade: pode comprar + quer agora → já; pode comprar + sem pressa → cadência; não pode comprar → encerrar com respeito e registrar o motivo.
- Pontuação só com peso explicado. Sem histórico, começar com regra de três níveis e calibrar depois de ter vendas suficientes para comparar.
- "Sem resposta" não é motivo de perda se a loja demorou: separar **lead não respondeu** de **loja não respondeu**.
- Motivos de perda: lista fechada de até oito, exclusivos, com um "outro" que é revisto todo mês.
- Mais leads que a capacidade de resposta: reduzir ou filtrar a entrada antes de pedir mais verba.

## 10. Indicadores

| Indicador | Fórmula | Leitura correta | Armadilha comum |
|---|---|---|---|
| Resposta no prazo | respondidos no prazo ÷ recebidos | Disciplina da operação | Contar resposta automática |
| Tempo de primeira resposta | mediana | O que o cliente típico espera | Média |
| Taxa de contato | leads que conversaram ÷ recebidos | Qualidade do contato e da agilidade | Misturar canais |
| Taxa de qualificação | qualificados ÷ contatados | Qualidade da origem | Mudar o critério no meio do período |
| Sem próxima ação | oportunidades abertas sem data ÷ abertas | Esquecimento | Data falsa só para limpar a lista |
| Conversão por coorte | vendas dos leads do período ÷ leads do período | Resultado justo | Dividir vendas de hoje por leads de hoje em ciclo longo |

**Indicador de negócio a que esta Skill responde:** conversão de lead qualificado em venda confirmada.

## 11. Formato dos entregáveis

Bloco ENTREGA com:

- **Mapa de entrada** com os pontos de perda.
- **Pipeline do cliente**: etapa · entra quando · dono · prazo · próxima ação · sai para.
- **Ficha de qualificação**: critério · eliminatório? · pergunta · o que fazer com cada resposta.
- **Regras**: origem, duplicidade, distribuição, prazo, escalonamento, motivos de perda.
- **Fila de resgate**: código · etapa · parado há · prioridade · próxima ação.
- **Rotina**: o que olhar por dia e por semana, em até 15 minutos.

## 12. Regras de segurança

- Nível máximo de ação: Preparar alteração. Não mover registro nem escrever em CRM.
- Lead aparece por código. Nome, telefone, endereço e conversa não saem de `data/`.
- Nenhum critério de qualificação baseado em característica pessoal protegida ou aparência.
- Quem pediu para não ser contatado sai da fila e permanece na lista de bloqueio.

## 13. Critérios de qualidade

- [ ] Toda etapa tem fato de entrada, dono, prazo e próxima ação.
- [ ] O pipeline cabe na ferramenta e na rotina reais do cliente.
- [ ] Origem rastreada e declarada estão separadas.
- [ ] Eliminatórios vêm antes de qualquer nota.
- [ ] Prazos respeitam a capacidade da equipe.
- [ ] Demora da loja não foi registrada como desinteresse do lead.
- [ ] Nenhum dado pessoal na entrega.

## 14. Referências técnicas atualizadas

| Fonte | Tema | URL | Verificado em |
|---|---|---|---|
| Meta for Developers | Leads de formulário: campos, origem e lead orgânico | https://developers.facebook.com/documentation/ads-commerce/marketing-api/guides/lead-ads/retrieving | 2026-12-29 |
| Planalto | LGPD, Lei 13.709/2018 | https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm | 2026-12-12 |
| PGI | Código de origem e etiquetas do WhatsApp | `docs/integrations/guia-crm-whatsapp.md` | 2026-12-29 |
| Especificação PGI, item 3.1 | Pipeline de 11 etapas | `PROJETO-PGI.txt` | 2026-12-29 |
