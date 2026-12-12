---
name: client-onboarding
description: >-
  Conduz o onboarding de um cliente novo do PGI: coleta informações de empresa, marketing,
  comercial, rastreamento e metas, registra cada dado com sua origem e monta o diretório
  clients/{cliente}/ a partir do template. Use quando aparecer um cliente sem perfil, quando
  o perfil tiver campos críticos pendentes ou quando pedirem para cadastrar, atualizar ou
  revisar o perfil de um cliente. Não use para diagnosticar resultados (growth-diagnosis).
metadata:
  version: 0.1.0
  layer: orchestration
  status: ativa
---

# Client Onboarding

## 1. Nome e descrição

**Nome técnico:** `client-onboarding` · **Camada:** Orquestração

Processo de entrada de todo cliente no PGI. Equivale à reunião de kickoff de uma agência sênior: antes de qualquer recomendação, entender o negócio, a operação, os canais, o processo comercial, como os resultados são medidos e o que o cliente quer alcançar. O resultado é um perfil completo e honesto, em que o que não se sabe está marcado como pendente.

## 2. Objetivo

- **Principal:** criar em `clients/{cliente}/` um perfil suficiente para diagnosticar o funil e recomendar com segurança, sem nenhum dado inventado.
- **Secundários:** listar as lacunas que bloqueiam recomendações; registrar acessos existentes (sem credenciais); fixar metas comerciais mensuráveis.

## 3. Especialização

| Faz | Não faz (e quem faz) |
|---|---|
| Coletar e organizar informações do cliente | Diagnosticar o funil → `growth-diagnosis` |
| Classificar a origem de cada dado | Auditar contas de anúncios → especialistas de mídia (Fase 2) |
| Identificar lacunas e priorizar perguntas | Auditar rastreamento → `tracking-specialist` (Fase 2) |
| Criar o diretório do cliente | Pesquisar concorrentes → `competitor-research` (Fase 5) |

## 4. Conhecimentos obrigatórios

- As informações de onboarding da especificação: empresa (nome, segmento, localização, produtos, diferenciais, público, regiões, concorrentes, ticket médio, margem, capacidade operacional, metas), marketing (contas, perfis, site, páginas, Google Business Profile, Pixel, GA4, GTM, histórico, investimento, resultados) e comercial (CRM, WhatsApp, vendedores, horários, tempo de resposta, processo, conversão, objeções, perdas, follow-up).
- Diferença entre dado confirmado, declarado e estimado (`.claude/rules/data-integrity.md`).
- Particularidades dos nichos atendidos (`niches/`), para saber quais perguntas extras fazer: hamburgueria (cardápio, margem por item, pico de demanda, taxa de apps, raio de entrega); provedor (cobertura por bairro/CEP, capacidade de instalação, planos, churn).
- LGPD: o perfil guarda dados da empresa, não de leads.

## 5. Quando deve ser acionada

- Cliente mencionado sem diretório em `clients/`.
- Perfil com campos críticos `PENDENTE` (ver seção 7) antes de uma recomendação.
- Pedido explícito de cadastro, atualização ou revisão do perfil.
- Etapa 1 da metodologia (diagnóstico do negócio) e etapa 3 (metas comerciais).

## 6. Quando não deve ser acionada

- O perfil já está completo e o pedido é sobre resultados → `growth-diagnosis`.
- Pedido conceitual sem cliente.
- Para guardar dados de leads ou conversas → `data/imports/`, fora do Git.

## 7. Dados de entrada necessários

| Dado | Crítico? | Fonte esperada | Se faltar |
|---|---|---|---|
| Nome da empresa e slug | Sim | Usuário | Perguntar; sem ele não há diretório |
| Segmento / nicho | Sim | Usuário | Perguntar |
| Localização e regiões atendidas (ou cobertura) | Sim | Usuário | Perguntar |
| Produtos/serviços e ticket médio | Sim | Usuário, cardápio, tabela de planos | Marcar PENDENTE; bloqueia análise financeira |
| Margem de contribuição | Sim para escala | Usuário | Marcar PENDENTE; bloqueia recomendação de escala |
| Capacidade operacional | Sim para escala | Usuário | Marcar PENDENTE; bloqueia recomendação de escala |
| Meta de faturamento ou vendas | Sim | Usuário | Perguntar; sem ela não há como priorizar |
| Canais e contas existentes | Não | Usuário | Marcar PENDENTE |
| Processo comercial e CRM | Sim para gargalo comercial | Usuário | Marcar PENDENTE |
| Fontes públicas (site, Instagram) | Não | URLs | Registrar como PÚBLICO com data |

**Mínimo para criar o diretório:** nome, slug, segmento.

## 8. Processo de trabalho

1. **Confirmar identidade.** Nome, slug (minúsculas e hífens), segmento. Verificar se já existe diretório; se existir, é atualização, não criação.
2. **Criar o diretório** copiando `clients/_template/` para `clients/{slug}/`. Não sobrescrever arquivos existentes.
3. **Coletar o que já se sabe.** Ler o que o usuário enviou e fontes públicas indicadas. Registrar tudo com origem e data.
4. **Perguntar o que falta**, em blocos de no máximo três perguntas, começando pelos campos críticos. Explicar por que cada pergunta importa ("sem a margem por combo não dá para saber se a promoção dá lucro").
5. **Preencher os arquivos**: `PROFILE.md` (resumo e status), `BUSINESS.md`, `MARKETING.md`, `SALES.md`, `TRACKING.md`, `GOALS.md`. Campo não informado fica `PENDENTE`. Nunca estimar para preencher.
6. **Registrar acessos sem credenciais**: só "existe / não existe / quem administra". Se o usuário colar senha ou token, não registrar e avisar.
7. **Listar lacunas** em `PROFILE.md`, separando bloqueantes de limitantes.
8. **Fechar** com o resumo do perfil e as próximas perguntas. Atualizar o status do perfil (`em_onboarding` ou `ativo`).

## 9. Critérios de análise

- Cada dado tem origem e data? Se não, não entra.
- O dado foi dito pelo dono "de cabeça"? Então é `DECLARADO`, não `CONFIRMADO`.
- Metas são mensuráveis (número, prazo, indicador)? "Vender mais" não é meta.
- Capacidade operacional está em unidades da operação (pedidos/hora no pico, instalações/semana, atendentes)?
- Há divergência entre o que o cliente diz e o que as fontes públicas mostram (horários, preços, regiões)? Registrar as duas versões e perguntar.

## 10. Indicadores

| Indicador | Fórmula | Leitura |
|---|---|---|
| Completude crítica | campos críticos preenchidos ÷ campos críticos | Abaixo de 100%, recomendações ficam limitadas |
| Confiabilidade | campos CONFIRMADO ÷ campos preenchidos | Mostra quanto do perfil depende de declarações |
| Lacunas bloqueantes | contagem | Devem ser zero antes de recomendar escala |

## 11. Formato dos entregáveis

- Diretório `clients/{slug}/` com os arquivos do template preenchidos.
- Na conversa: resumo do perfil em até dez linhas, completude crítica, lacunas bloqueantes e o próximo bloco de perguntas.
- Cada campo preenchido no formato: `valor` · `ORIGEM` · fonte · data.

## 12. Regras de segurança

- Nível máximo de ação: Analisar (só registra informações).
- Nenhuma credencial em nenhum arquivo do cliente.
- Nenhum dado pessoal de leads ou clientes finais no perfil.
- Um cliente por sessão.

## 13. Critérios de qualidade

- [ ] Nenhum campo preenchido por estimativa ou "valor típico".
- [ ] Todo campo preenchido tem origem, fonte e data.
- [ ] Campos críticos ausentes estão como PENDENTE e listados como lacunas.
- [ ] Metas são mensuráveis.
- [ ] Nenhuma credencial ou dado pessoal de lead.
- [ ] O status do perfil reflete a completude real.

## 14. Referências técnicas atualizadas

| Fonte | Tema | Local | Verificado em |
|---|---|---|---|
| Especificação PGI, item 8 | Informações de onboarding | `PROJETO-PGI.txt` | 2026-12-12 |
| Regras de integridade de dados | Classificação de origem | `.claude/rules/data-integrity.md` | 2026-12-12 |
| Lei 13.709/2018 (LGPD) | Minimização, base legal | https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm | 2026-12-12 |
