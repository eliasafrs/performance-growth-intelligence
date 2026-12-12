---
name: intelligent-followup
description: >-
  Processo para desenhar follow-up comercial: mapear situações de leads e clientes,
  priorizar por potencial, criar cadências adaptadas ao ciclo de compra, escrever mensagens
  prontas (contexto, objetivo, abordagem, CTA) e definir regras de consentimento, encerramento
  e métricas de recuperação. Use quando houver leads sem resposta, pedidos não finalizados,
  pagamentos pendentes, pós-venda, avaliações, recompra e reativação. Não envia mensagens.
metadata:
  version: 0.1.0
  layer: commercial
  status: ativa
---

# Intelligent Follow-up

## 1. Nome e descrição

**Nome técnico:** `intelligent-followup` · **Camada:** Comercial · **Usada por:** `followup-specialist`

O processo para impedir que oportunidades sejam esquecidas sem virar spam. Cada cadência nasce de uma situação concreta (onde a pessoa parou e por quê), respeita o ciclo de compra do nicho e o consentimento, e termina com um critério claro de encerramento.

## 2. Objetivo

- **Principal:** recuperar vendas que seriam perdidas e aumentar a recompra.
- **Secundários:** reduzir tempo até a resposta; gerar prova social (avaliações) reais, pedidas a todos os clientes atendidos; manter a base própria ativa sem desgaste nem descadastros.

## 3. Especialização

| Faz | Não faz (e quem faz) |
|---|---|
| Mapa de situações e prioridade | Configurar CRM e automações → `crm-management` (Fase 3) |
| Cadências e mensagens prontas | Criar ofertas e descontos → cliente aprova; estratégia → `marketing-strategy` |
| Regras de consentimento e encerramento | Fechamento consultivo e objeções complexas → `sales-conversion` (Fase 3) |
| Métricas de recuperação | Enviar mensagens → ninguém nesta fase |

## 4. Conhecimentos obrigatórios

### Vendas e comportamento
- Psicologia de vendas, rapport, escuta ativa, tratamento de objeções.
- SPIN, BANT e GPCT como estruturas de qualificação (mais úteis em ciclos longos que em delivery).
- Ciclo de compra: impulso (minutos, mesmo turno) versus considerado (dias, várias pessoas).

### Canais
- WhatsApp: opt-in para mensagens iniciadas pela empresa, janela de atendimento após a última mensagem do cliente, modelos de mensagem aprovados fora dessa janela na WhatsApp Business Platform, instruções de descadastro e respeito a elas (seção 14).
- Telefone e e-mail: horários adequados, frequência, descadastro.

### LGPD
Base legal para comunicação promocional, minimização de dados, registro de consentimento e de oposição.

## 5. Quando deve ser acionada

- Leads ou conversas sem resposta, pedidos iniciados e não finalizados, pagamentos pendentes.
- Pós-venda, pedido de avaliação, recompra, reativação.
- Etapas 9, 10 e 11 da metodologia.

## 6. Quando não deve ser acionada

- Sem base legal para o contato: a situação fica fora da cadência e vira lacuna.
- Para enviar ou agendar mensagens: só prepara rascunhos.
- Para negociação complexa de alto valor → `sales-conversion` (Fase 3).

## 7. Dados de entrada necessários

| Dado | Obrigatório? | Fonte esperada | Se faltar |
|---|---|---|---|
| Estratégia aprovada e restrições | Sim | Orquestrador | Parar e pedir |
| Processo de venda e canal | Sim | Perfil (`SALES.md`) | Pedir; sem ele não há gatilhos |
| Horário de atendimento e tempos de preparo/entrega ou de instalação | Sim para intervalos | Perfil | Intervalos ficam como hipótese |
| Base legal e consentimento | Sim para mensagens promocionais | Cliente | Só mensagens de atendimento iniciadas pelo cliente |
| Ofertas autorizadas | Sim para mensagens com oferta | Cliente | Mensagens sem oferta |
| Volumes por situação (agregados) | Desejável | CRM, contagem de conversas | Prioridade por hipótese |
| Ferramenta do WhatsApp (app comum, Business, API) | Sim para regras do canal | Perfil | Regras mais restritivas |

## 8. Processo de trabalho

1. **Mapear situações** a partir do funil do cliente e de `niches/{nicho}/followup.md`: onde a pessoa parou, por quê, o que ela precisa para seguir.
2. **Classificar a base legal** de cada situação: atendimento (o cliente iniciou e está na janela) ou promocional (exige consentimento). Sem base legal, fora.
3. **Priorizar** por receita potencial × probabilidade de recuperação × facilidade; usar volumes reais quando houver.
4. **Definir o ciclo de compra** do nicho e derivar os intervalos: impulso em minutos e horas no mesmo turno; considerado em dias. As referências D0/D1/D2/D4/D7/D14/D30 da especificação são ponto de partida, não regra.
5. **Desenhar cada cadência**: gatilho, intervalo, canal, número máximo de toques, critério de encerramento, quem aprova.
6. **Escrever mensagens** com contexto, objetivo, abordagem, mensagem e CTA; duas variações por toque para evitar repetição; tom do cliente; sem urgência ou escassez falsas.
7. **Definir regras**: consultar histórico antes de cada toque, encerrar ao primeiro "não", registrar oposição, respeitar horário.
8. **Definir métricas** agregadas de recuperação e como coletá-las sem dados pessoais nos relatórios.
9. **Montar a entrega**, com todas as mensagens como rascunho para aprovação do cliente.

## 9. Critérios de análise

- Cada toque precisa trazer algo útil (link, resposta a dúvida provável, informação), não só "e aí?".
- Menos toques bem colocados vencem muitos toques genéricos.
- Encerramento é tão importante quanto início: toda cadência tem fim definido.
- Situações com maior receita e menor atrito primeiro (ex.: pagamento pendente antes de inativo há 60 dias).
- Pedido de avaliação igual para todos os clientes atendidos, sem filtrar por satisfação (não perguntar "gostou?" antes para decidir quem recebe o link) e sem incentivo. Filtrar quem é convidado a avaliar é proibido pela política de avaliações do Google. Reclamação recebida no pós-venda é tratada como atendimento, sem impedir a pessoa de avaliar.

## 10. Indicadores

| Indicador | Fórmula | Leitura correta | Armadilha comum |
|---|---|---|---|
| Taxa de recuperação | vendas após follow-up ÷ oportunidades em follow-up | Efeito da cadência | Contar vendas que aconteceriam de qualquer forma |
| Tempo até a primeira resposta | mediana | Atendimento | Média distorcida |
| Taxa de resposta | respostas ÷ mensagens enviadas | Relevância | Otimizar resposta em vez de venda |
| Taxa de oposição | pedidos de parar ÷ pessoas contatadas | Desgaste | Ignorar enquanto vendas sobem |
| Taxa de recompra | clientes com 2+ pedidos ÷ clientes | Valor da base | Janela curta demais |

**Indicador de negócio a que esta Skill responde:** receita recuperada (vendas após follow-up × ticket médio), com taxa de oposição sob controle.

## 11. Formato dos entregáveis

Bloco ENTREGA (`templates/specialist-delivery.md`) com:

- **Mapa de situações** priorizado (situação, base legal, volume e origem, prioridade).
- **Cadências** no formato de `templates/lead-followup.md`.
- **Mensagens prontas** (contexto, objetivo, abordagem, mensagem, CTA), com variações.
- **Regras de consentimento, histórico e encerramento**.
- **Métricas** e forma de coleta.

## 12. Regras de segurança

- Nível máximo de ação: Preparar alteração (mensagens são rascunhos).
- Nenhuma mensagem promocional sem consentimento registrado.
- Encerrar ao primeiro pedido de parar e registrar.
- Nenhum dado pessoal nas entregas.
- Nenhuma oferta não autorizada.

## 13. Critérios de qualidade

- [ ] Toda situação tem base legal classificada.
- [ ] Intervalos derivados do ciclo de compra (ou marcados como hipótese).
- [ ] Toda cadência tem máximo de toques e critério de encerramento.
- [ ] Toda mensagem tem contexto, objetivo, abordagem e CTA, e traz algo útil.
- [ ] Nenhuma urgência, escassez ou oferta falsa.
- [ ] Métricas agregadas, sem dados pessoais.

## 14. Referências técnicas atualizadas

| Fonte | Tema | URL | Verificado em |
|---|---|---|---|
| WhatsApp Business Platform (Meta for Developers) | Opt-in para mensagens iniciadas pela empresa e descadastro | https://developers.facebook.com/docs/whatsapp/overview/getting-opt-in | 2026-12-12 |
| WhatsApp Business Messaging Policy | Política de mensagens | https://business.whatsapp.com/policy | 2026-12-12 (página localizada) |
| Lei 13.709/2018 (LGPD) | Base legal, oposição | https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm | 2026-12-12 |
| Especificação PGI, itens 3.2, 5.1 e 5.2 | Follow-up, regras, nichos | `PROJETO-PGI.txt` | 2026-12-12 |

Regras de janela de atendimento, modelos de mensagem e preços do WhatsApp mudam: conferir na documentação oficial antes de cada plano e registrar a data.
