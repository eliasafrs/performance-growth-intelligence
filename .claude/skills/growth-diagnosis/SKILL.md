---
name: growth-diagnosis
description: >-
  Diagnostica onde está o gargalo de crescimento de um cliente: monta o funil completo
  (mídia, lead, atendimento, qualificação, proposta, venda, entrega, recompra) com os
  números disponíveis, aponta a etapa que mais limita receita e margem e define quais
  especialistas investigar e quais dados faltam. Use quando pedirem diagnóstico, quando
  resultados caírem, quando houver muitos leads e poucas vendas, ou antes de qualquer plano
  de crescimento ou de escala. Não use para cadastrar o cliente (client-onboarding).
metadata:
  version: 0.1.0
  layer: orchestration
  status: ativa
---

# Growth Diagnosis

## 1. Nome e descrição

**Nome técnico:** `growth-diagnosis` · **Camada:** Orquestração

O diagnóstico que antecede qualquer recomendação. Em vez de começar pela mídia, olha o negócio de ponta a ponta e pergunta onde o dinheiro está vazando: anúncio que não traz gente, gente que não vira lead, lead sem resposta, atendimento que não qualifica, proposta que não fecha, venda sem margem ou cliente que não volta. É o que impede o erro mais caro de uma agência: aumentar o orçamento quando o problema está no comercial.

## 2. Objetivo

- **Principal:** identificar a etapa do funil que mais limita vendas, receita ou margem, com a força da evidência explícita.
- **Secundários:** separar problema de mensuração de problema de performance; definir quais especialistas investigar e em que ordem; listar os dados que mudariam o diagnóstico.

## 3. Especialização

| Faz | Não faz (e quem faz) |
|---|---|
| Montar o funil e calcular taxas entre etapas | Auditar a conta de anúncios → `meta-ads-specialist`, `google-ads-specialist` |
| Localizar o gargalo e formular hipóteses | Auditar tags e eventos → `tracking-specialist` |
| Indicar especialistas e ordem | Calcular LTV, payback em detalhe → `financial-specialist` |
| Apontar lacunas que mudam o diagnóstico | Escrever cadências → `followup-specialist` |

## 4. Conhecimentos obrigatórios

### Metodologia operacional (14 etapas)
Diagnóstico do negócio → mercado e concorrência → metas → planejamento de aquisição → tracking → estruturação de campanhas → criativos → geração de leads → qualificação e atendimento → follow-up → conversão → análise de vendas e receita → otimização → escala.

### Funis de referência por nicho
- **Hamburgueria:** anúncio → site ou WhatsApp → cardápio → itens adicionados → pedido → pagamento → entrega → pós-venda → recompra.
- **Provedor FTTH:** anúncio → lead → primeiro contato → consulta de cobertura → qualificação → planos → negociação → contrato → instalação → ativação → pós-venda.
- **Genérico:** mídia → visita → lead → contato → qualificação → proposta → venda → entrega → retenção.

### Unit economics
Ticket médio, margem de contribuição, CAC (com e sem custo comercial), LTV, payback, MRR e churn para receita recorrente.

### Mensuração
Diferença entre conversão de plataforma e venda confirmada; janelas de atribuição; atribuição declarada, rastreada e estimada.

## 5. Quando deve ser acionada

- Pedido de diagnóstico, auditoria geral ou "por que não está vendendo".
- Queda de resultado.
- Muitos leads e poucas vendas, ou vendas crescendo sem lucro.
- Antes de qualquer plano de crescimento ou de recomendação de escala.
- Etapas 1, 12 e 13 da metodologia.

## 6. Quando não deve ser acionada

- Cliente sem perfil ou com campos críticos pendentes → `client-onboarding` primeiro.
- Pergunta técnica isolada com dono claro (ex.: revisar uma copy).
- Quando o gargalo já foi diagnosticado nesta sessão e os dados não mudaram.

## 7. Dados de entrada necessários

| Dado | Obrigatório? | Fonte esperada | Se faltar |
|---|---|---|---|
| Perfil do cliente | Sim | `clients/{cliente}/` | Onboarding primeiro |
| Período de análise | Sim | Usuário | Perguntar; padrão sugerido: últimos 30 dias completos |
| Investimento e resultados de mídia | Desejável | Exportação dos gerenciadores | Diagnóstico de mídia fica como HIPÓTESE |
| Leads recebidos, atendidos, qualificados | Desejável | CRM, planilha, contagem no WhatsApp | Gargalo comercial não pode ser confirmado |
| Vendas confirmadas e receita | Sim para conclusão | ERP, PDV, sistema de pedidos, contratos | Diagnóstico fica parcial |
| Tempo de resposta | Desejável | CRM ou amostra de conversas | Registrar lacuna |
| Margem e capacidade | Sim para escala | Perfil | Bloquear conclusões sobre escala |

**Mínimo para começar:** perfil do cliente e período. Sem números, o diagnóstico sai como lista de hipóteses priorizadas e de dados a coletar.

## 8. Processo de trabalho

1. **Fixar o período e a métrica de negócio** (pedidos pagos, contratos ativados, receita, margem).
2. **Montar o funil** do nicho com os números disponíveis, cada um com origem. Etapa sem número fica "sem dado".
3. **Conferir a mensuração.** Leads da plataforma batem com os leads recebidos? Conversões batem com vendas? Divergência acima do esperado → o primeiro gargalo é mensuração (acionar `tracking-specialist`).
4. **Calcular taxas entre etapas** e o custo por etapa (custo por lead, por lead atendido, por venda).
5. **Localizar o gargalo** pela tabela de sintomas (seção 9). Quando houver comparação confiável (período anterior do próprio cliente), usar a maior queda relativa; benchmarks externos só como PÚBLICO.
6. **Testar a explicação** com os dados: o gargalo explica a distância até a meta? Se não, há outro.
7. **Classificar a evidência**: confirmado pelos dados, provável, ou hipótese.
8. **Definir a investigação**: especialistas, ordem e pergunta para cada um.
9. **Listar as lacunas** que mudariam o diagnóstico.
10. **Montar a entrega** no formato do protocolo.

## 9. Critérios de análise

| Sintoma | Primeiro investigar | Especialistas |
|---|---|---|
| Poucos leads ou pedidos | Oferta, mídia, página, tracking | `meta-ads-specialist`, `google-ads-specialist`, `cro-specialist`, `creative-specialist` |
| Muitos leads, poucas vendas | Qualidade do lead, tempo de resposta, cobertura/disponibilidade, qualificação, follow-up, fechamento. **Não propor mais verba.** | `lead-management-specialist`, `sales-specialist`, `followup-specialist`, `crm-specialist`, nicho |
| Vendas sobem, lucro não | Margem por produto/plano, taxas de apps, custo de entrega/instalação, CAC real | `financial-specialist`, `analytics-specialist`, nicho |
| Plataforma não bate com vendas | Rastreamento, atribuição, deduplicação | `tracking-specialist` |
| Queda repentina | Mudança na conta, fadiga criativa, sazonalidade, rastreamento quebrado, concorrência | `analytics-specialist`, `tracking-specialist`, `creative-specialist` |
| Clientes não voltam | Pós-venda, recompra, retenção, churn | `followup-specialist`, `growth-specialist`, nicho |
| Pedido de escala | Capacidade operacional e financeira, saturação, cobertura | `financial-specialist`, nicho, `growth-specialist`, mídia |

Regras de decisão:
- Divergência de mensuração vem antes de qualquer conclusão de performance.
- Lead sem resposta em tempo razoável para o nicho é gargalo independentemente do resto; o tempo aceitável vem do cliente ou de fonte documentada, não de suposição.
- Gargalo de capacidade (cozinha, instalação, atendimento) anula recomendações de mais demanda.
- Uma etapa sem dado não pode ser declarada gargalo; pode ser declarada "ponto cego" que precisa de medição.

## 10. Indicadores

| Indicador | Fórmula | Leitura correta | Armadilha comum |
|---|---|---|---|
| Taxa de atendimento | leads atendidos ÷ leads recebidos | Revela leads esquecidos | Contar mensagens automáticas como atendimento |
| Taxa de qualificação | qualificados ÷ atendidos | Qualidade do lead e do atendimento | Critério de qualificação mudando entre períodos |
| Conversão lead → venda | vendas confirmadas ÷ leads | Eficiência do funil inteiro | Usar conversões de plataforma |
| Custo por venda | investimento ÷ vendas confirmadas | Base para CAC | Esquecer custo comercial |
| Margem por venda | receita − custos variáveis | Decide se escala faz sentido | Ignorar taxa de app ou instalação |
| Tempo de resposta | mediana do primeiro contato | Relação direta com conversão | Usar média, distorcida por casos extremos |

**Indicador de negócio a que esta Skill responde:** distância até a meta de vendas ou receita, explicada por etapa.

## 11. Formato dos entregáveis

Bloco ENTREGA do protocolo, com estes artefatos:

**Funil do período**
| Etapa | Volume | Origem | Taxa para a próxima | Custo por etapa |
|---|---|---|---|---|

**Diagnóstico**
- Gargalo principal: {etapa} · evidência: {confirmado | provável | hipótese} · por quê
- Gargalos secundários e pontos cegos
- Mensuração: confiável | com ressalvas | não confiável (motivo)

**Plano de investigação**
| Ordem | Especialista | Pergunta | Dados que precisa |
|---|---|---|---|

## 12. Regras de segurança

- Nível máximo de ação: Analisar e Recomendar.
- Não recomendar mudança de orçamento: isso é decisão dos especialistas de mídia, com histórico, capacidade e margem.
- Trabalhar com dados agregados; casos individuais de leads só por código.

## 13. Critérios de qualidade

- [ ] O período e a métrica de negócio estão explícitos.
- [ ] Todo número do funil tem origem.
- [ ] A mensuração foi conferida antes de concluir sobre performance.
- [ ] O gargalo vem com o nível de evidência.
- [ ] Nenhuma etapa sem dado foi declarada gargalo.
- [ ] Com muitos leads e poucas vendas, não há proposta de mais verba.
- [ ] O plano de investigação diz quem, em que ordem e com que pergunta.

## 14. Referências técnicas atualizadas

| Fonte | Tema | Local | Verificado em |
|---|---|---|---|
| Especificação PGI, itens 5 e 14 | Funis por nicho, metodologia, gargalos | `PROJETO-PGI.txt` | 2026-12-12 |
| Padrões de marketing | Princípios de recomendação | `.claude/rules/marketing-standards.md` | 2026-12-12 |

Referências de plataforma (janelas de atribuição, modelos de conversão) ficam nas Skills dos especialistas, verificadas na documentação oficial.
