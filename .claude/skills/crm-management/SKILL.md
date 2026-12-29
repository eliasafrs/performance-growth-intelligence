---
name: crm-management
description: >-
  Processo de CRM e automação comercial: escolha da ferramenta, desenho de campos, etapas,
  etiquetas e tarefas, integração de WhatsApp, formulários e anúncios, regras de automação,
  retorno de vendas às plataformas, implantação e qualidade dos dados. Use quando pedirem
  CRM, automação, integração de leads, etiquetas do WhatsApp, Chatwoot, bot de atendimento
  ou quando o registro das vendas estiver incompleto. Não use para definir critérios de
  qualificação (lead-management) nem para escrever mensagens (intelligent-followup).
metadata:
  version: 0.1.0
  layer: commercial
  status: ativa
---

# CRM e automação comercial

## 1. Nome e descrição

**Nome técnico:** `crm-management` · **Camada:** Inteligência Comercial · **Usada por:** `crm-specialist`

O processo para que a ferramenta sirva à venda, e não o contrário. Começa no processo comercial que já existe, escolhe a opção mais simples que resolve, automatiza só o que está estável e mede se as pessoas usam. Reaproveita o que está pronto antes de propor construir.

## 2. Objetivo

- **Principal:** toda oportunidade registrada com origem, etapa, dono e resultado, com o mínimo de digitação.
- **Secundários:** avisar antes de esquecer; devolver venda confirmada à mídia; proteger os dados dos clientes finais.

## 3. Especialização

| Faz | Não faz (e quem faz) |
|---|---|
| Comparar e recomendar ferramenta | Critérios de etapa e qualificação → `lead-management` |
| Modelo de dados, campos, permissões | Texto das mensagens automáticas → `intelligent-followup`, `performance-copywriting` |
| Especificar automações e integrações | Eventos do site e das plataformas → `tracking-implementation` |
| Plano de implantação, migração e treino | Contratar, instalar ou escrever no CRM → responsável, com aprovação |
| Auditoria de qualidade dos dados | Análise de resultado → `performance-analysis` |

## 4. Conhecimentos obrigatórios

### O que já existe no PGI
- Etapa 1 (ADR 0006): código de origem no link, coletor `wa.php`, etiquetas no WhatsApp Business e planilha de pedidos.
- Etapa 2 (ADR 0007): Chatwoot com a API oficial em coexistência; etiqueta `pago` e atributo `valor_pedido` registram a venda; `pgi_integrations.py` lê sem alterar.
- Antes de propor ferramenta nova, dizer o que essas etapas não resolvem para o cliente em questão.

### WhatsApp Business Platform (conferir antes de cada plano)
- Janela de atendimento de 24 horas, reaberta a cada mensagem do cliente. Fora dela, só modelo aprovado (marketing, utilidade ou autenticação).
- Desde 01/10/2026: 1.000 mensagens de serviço grátis por número por mês; as seguintes são cobradas, assim como as de utilidade dentro da janela. Sem forma de pagamento cadastrada, a entrega das pagas pode parar.
- Conversa iniciada por anúncio Click-to-WhatsApp (app Android ou iOS) abre janela gratuita de até 7 dias após a primeira resposta.
- Ferramentas que espelham o WhatsApp Web ficam fora: não são o canal oficial e colocam o número em risco.

### Integração
- Webhook avisa que algo aconteceu; API busca ou grava. Todo webhook precisa de autenticação, repetição segura (processar duas vezes não duplica) e fila de erro.
- Leads de formulário da Meta: aviso em tempo real com `leadgen_id` e busca dos campos pela API, ou exportação CSV.
- Chatwoot: automação por evento (conversa criada, atualizada ou aberta, mensagem criada) com ações como atribuir pessoa ou time, etiquetar, enviar mensagem e disparar webhook.

### Dados
Campo obrigatório é imposto sobre o atendente. Cada um precisa responder: quem usa isso para decidir o quê?

## 5. Quando deve ser acionada

- Pedido de CRM, automação, integração, etiquetas ou bot.
- Vendas sem registro, origem vazia, etapas desatualizadas.
- Mais de uma pessoa atendendo o mesmo número.
- Etapas 8, 9 e 10 da metodologia.

## 6. Quando não deve ser acionada

- Processo comercial ainda indefinido → `lead-management` primeiro. Automatizar confusão só a acelera.
- O problema é o que se diz na conversa → `sales-conversion`.
- Medição do site → `tracking-implementation`.

## 7. Dados de entrada necessários

| Dado | Obrigatório? | Fonte esperada | Se faltar |
|---|---|---|---|
| Pipeline e regras de passagem | Sim | `lead-management` | Pedir ao orquestrador |
| Volume de contatos por mês e pico | Sim | `SALES.md`, amostra | Dimensionar por cenário, marcado |
| Pessoas que atendem e aparelhos | Sim | `SALES.md` | Perguntar |
| Sistemas em uso (PDV, ERP, marketplace) | Sim | Cliente | Perguntar |
| Orçamento mensal e quem mantém | Sim | Cliente | Comparar opções sem recomendar compra |
| Situação do número e da conta Meta | Sim para API oficial | `TRACKING.md` | Etapa condicionada |

**Mínimo para começar:** pipeline, volume e quem atende.

## 8. Processo de trabalho

1. **Descrever o processo atual** passo a passo e marcar onde a informação se perde ou é digitada duas vezes.
2. **Escolher o nível** suficiente:

| Nível | Serve quando | Sinal para subir |
|---|---|---|
| 0. WhatsApp Business + etiquetas + planilha | Uma pessoa, venda em uma conversa | Contato esquecido ou duas pessoas atendendo |
| 1. Caixa compartilhada (ex.: Chatwoot) | Várias pessoas, um número | Precisa de funil com valor, tarefas e previsão |
| 2. CRM de vendas | Ciclo de dias, equipe, visita ou instalação | Integração com cobrança e contrato |
| 3. Sistema do setor (ERP de provedor, gestor de pedidos) | Operação já vive nele | Funil dele não atende o comercial |

3. **Comparar 2 ou 3 opções** no site de cada fornecedor, na data: função essencial, canal oficial, custo total (mensalidade, mensagens, implantação), exportação dos dados, LGPD, esforço de saída.
4. **Modelar os dados**: contato, oportunidade, venda, com campos mínimos, tipo, obrigatoriedade, quem preenche e quem usa.
5. **Especificar automações** no formato gatilho → condição → ação → exceção → aviso de falha. Começar por três: lead sem resposta, oportunidade sem próxima ação, venda confirmada sem valor.
6. **Desenhar integrações**: origem, destino, dado, chave única, frequência, tratamento de erro, quem recebe o alerta.
7. **Planejar a volta da venda à mídia**: só venda confirmada, com consentimento, em simulação (ADR 0005 e 0006).
8. **Definir acesso e retenção**: perfis, quem exporta, por quanto tempo se guarda, como se exclui.
9. **Implantar em etapas**: limpar dados → piloto com uma pessoa por uma semana → ajuste → todos → desligar o antigo. Com critério para voltar atrás.
10. **Montar a entrega** com testes de aceite.

## 9. Critérios de análise

- A melhor ferramenta é a mais simples que a equipe usa todo dia.
- Configurar o que existe vem antes de comprar; comprar, antes de construir.
- Automatizar lembrete e registro; manter humano em objeção, reclamação, exceção e preço.
- Mensagem automática se identifica como automática e oferece atendimento humano.
- Bot só com perguntas frequentes documentadas, saída fácil para pessoa e medição de quem desiste.
- Integração não oficial é recusada, mesmo que seja mais barata.
- Se não dá para exportar os dados, isso é custo e entra na comparação.

## 10. Indicadores

| Indicador | Fórmula | Leitura correta | Armadilha comum |
|---|---|---|---|
| Registro completo | vendas com origem, valor e data ÷ vendas do caixa | Confiança em todo o resto | Comparar só dentro do CRM |
| Uso real | dias com atualização ÷ dias trabalhados, por pessoa | Adoção | Contar login |
| Sem próxima ação | abertas sem tarefa ÷ abertas | Esquecimento | Tarefa automática genérica |
| Falhas de integração | eventos com erro ÷ eventos | Saúde técnica | Descobrir pelo cliente |
| Custo por venda registrada | custo mensal da ferramenta ÷ vendas | Proporção | Ignorar o tempo da equipe |

**Indicador de negócio a que esta Skill responde:** percentual de vendas do caixa com origem conhecida.

## 11. Formato dos entregáveis

Bloco ENTREGA com:

- **Recomendação de nível** e comparação datada das opções.
- **Dicionário de dados**: campo · tipo · obrigatório · quem preenche · quem usa · guardar por.
- **Especificação de automações**: gatilho · condição · ação · exceção · falha · mensagem (se houver).
- **Mapa de integrações**.
- **Matriz de acesso**.
- **Plano de implantação** com testes de aceite, treino de 30 minutos e volta atrás.

## 12. Regras de segurança

- Nível máximo de ação: Preparar alteração. Conectores de CRM e mensagens estão bloqueados; a leitura é só pelos scripts do PGI.
- Nunca pedir ou gravar token e senha. Credenciais ficam no ambiente do cliente.
- Menor acesso possível; exportação restrita; saída de funcionário remove o acesso no dia.
- Não migrar contatos sem base legal nem importar lista comprada.
- Preço e regra de fornecedor sempre com data de consulta.

## 13. Critérios de qualidade

- [ ] O processo comercial foi definido antes da ferramenta.
- [ ] A opção de não contratar nada foi avaliada.
- [ ] Todo campo tem um uso.
- [ ] Cada automação tem exceção e aviso de falha.
- [ ] O custo total está com fonte e data.
- [ ] Há piloto, teste de aceite e forma de voltar atrás.
- [ ] LGPD: acesso, retenção e exclusão definidos.

## 14. Referências técnicas atualizadas

| Fonte | Tema | URL | Verificado em |
|---|---|---|---|
| Meta for Developers | Preços e janelas da WhatsApp Business Platform | https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing | 2026-12-29 |
| Meta for Developers | Recuperação de leads de formulário | https://developers.facebook.com/documentation/ads-commerce/marketing-api/guides/lead-ads/retrieving | 2026-12-29 |
| Chatwoot | Automações: eventos e ações | https://www.chatwoot.com/hc/user-guide/articles/1677689800-how-to-use-automation | 2026-12-29 |
| PGI | ADR 0006 e ADR 0007 | `docs/decisions/` | 2026-12-29 |
| Especificação PGI, item 3.4 | Escopo do especialista | `PROJETO-PGI.txt` | 2026-12-29 |
