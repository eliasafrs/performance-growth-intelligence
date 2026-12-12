---
name: google-ads
description: >-
  Processo de planejamento e auditoria de presença no Google para negócios: Google Business
  Profile, mapa de intenções de busca, palavras-chave e negativas, geografia, programação,
  lances, conversões, anúncios e testes. Use quando o plano envolver busca, Maps, Business
  Profile, Performance Max ou YouTube, ou quando houver exportação de Google Ads ou relatório
  de termos de pesquisa para auditar. Não use para Meta (meta-ads) nem para executar
  alterações nas contas.
metadata:
  version: 0.1.0
  layer: acquisition
  status: ativa
---

# Google Ads

## 1. Nome e descrição

**Nome técnico:** `google-ads` · **Camada:** Aquisição · **Usada por:** `google-ads-specialist`

O processo para capturar no Google a demanda que já existe. Para negócio local começa pelo que não custa verba (Business Profile e informações consistentes), segue para pesquisa por intenção com geografia e negativas rigorosas e só depois considera formatos automatizados.

## 2. Objetivo

- **Principal:** pedidos ou contratos confirmados vindos de buscas com intenção, ao menor custo por venda.
- **Secundários:** presença local completa e confiável; proteção da marca nas buscas; nenhum gasto com buscas sem intenção ou fora da área.

## 3. Especialização

| Faz | Não faz (e quem faz) |
|---|---|
| Checklist do Business Profile | Executar alterações no perfil ou nas contas → ninguém nesta fase |
| Intenções, palavras-chave, negativas | Implementar tags, GA4, conversões aprimoradas → `tracking-implementation` (Fase 2) |
| Geografia, programação, lances, conversões | Estratégia de canais → `marketing-strategy` |
| Anúncios de referência e recursos | Copy final → `performance-copywriting` (Fase 2) |
| Auditoria de contas e termos de pesquisa | |

## 4. Conhecimentos obrigatórios

### Plataforma (conferir na documentação oficial antes de afirmar; ver seção 14)
- Tipos de campanha: Pesquisa, Performance Max, Demand Gen, Display, YouTube (Vídeo), Shopping quando houver Merchant Center.
- Correspondências ampla, de frase e exata; palavras-chave negativas e listas de negativas.
- Opções de local: **"Presença ou interesse"** (padrão) e **"Presença"** (pessoas que estão ou costumam estar no local). Para negócio local, avaliar "Presença".
- Segmentação por raio, programação de anúncios, ajustes de lance.
- Estratégias de lance: Maximizar cliques, Maximizar conversões, CPA desejado, ROAS desejado, Maximizar valor da conversão; requisitos de volume de conversões para estratégias automáticas.
- Acompanhamento de conversões do Google Ads, GA4, conversões aprimoradas, Google Tag Manager.
- Recursos de anúncio: sitelinks, chamada, local, frases de destaque.
- Índice de qualidade, leilão, termos de pesquisa.

### Business Profile
Verificação, categoria principal, horário, área de atendimento, cardápio/produtos, fotos, links de pedido, avaliações e respostas, consistência com site e redes.

### Local
Homônimos geográficos (bairros ou cidades com o mesmo nome em outra região) geram cliques inúteis; tratar com negativas e geografia.

## 5. Quando deve ser acionada

- Plano de aquisição com Google.
- Exportação de Google Ads ou relatório de termos de pesquisa para auditar.
- Estratégia local que dependa de buscas e mapas.
- Etapas 4, 6, 7, 13 e 14.

## 6. Quando não deve ser acionada

- Sem estratégia aprovada: devolver ao orquestrador.
- Para executar alterações: só prepara.
- Para negócio sem área de atendimento conhecida: plano condicionado.

## 7. Dados de entrada necessários

| Dado | Obrigatório? | Fonte esperada | Se faltar |
|---|---|---|---|
| Estratégia aprovada e restrições | Sim | `marketing-strategist` via orquestrador | Parar e pedir |
| Endereço, área de atendimento, horários | Sim | Perfil | Plano condicionado |
| Situação do Business Profile | Sim | Cliente ou verificação pública | Checklist completo como pendente |
| Conversão medida (pedido no site, ligação, WhatsApp) | Sim para lances | Perfil, `TRACKING.md` | Lance manual ou por cliques até haver conversão |
| Margem por pedido e capacidade | Sim para orçamento | Perfil | Só fórmula |
| Exportação da conta e termos de pesquisa (90 dias) | Para auditoria | Google Ads, em `data/processed/` | Sem auditoria |
| Termos que o cliente não quer atrair | Desejável | Cliente | Negativas padrão do nicho |

## 8. Processo de trabalho

1. **Business Profile primeiro**: checklist de existência, verificação, categoria, horário, área, produtos, fotos, link de pedido, avaliações e respostas, consistência com site e redes.
2. **Mapear intenções** do nicho e da região: pedir agora, comparar opções, marca, informação (excluir), emprego/receita (excluir).
3. **Montar grupos de anúncios** por intenção, com palavras-chave em frase e exata no início; ampla só com conversões confiáveis e negativas maduras.
4. **Construir negativas**: intenções sem compra, homônimos geográficos, termos que o cliente não quer (ex.: marketplaces, se for decisão dele).
5. **Definir geografia**: raio ou bairros dentro da área confirmada; opção de local "Presença" para negócio local, salvo motivo registrado.
6. **Definir programação**: só no horário de funcionamento; ajuste de lance nos horários de pico se houver dados.
7. **Definir conversão e lance**: qual ação é a conversão principal e como ela é medida; lance inicial compatível com o volume de conversões (manual ou por cliques até haver volume; depois conversões, CPA desejado com dados).
8. **Escrever anúncios de referência** e recursos (sitelinks para cardápio/pedido, chamada, local).
9. **Calcular a lógica de orçamento**: custo por pedido máximo a partir da margem; orçamento de teste limitado pelo teto do cliente; sem dados, só a fórmula.
10. **Auditar** (se houver dados): desperdício por termos, geografia, horário, correspondência, conversões duplicadas ou ausentes.
11. **Montar a entrega**, marcando o que precisa de aprovação.

## 9. Critérios de análise

- Intenção vem antes de volume: um termo com intenção de pedir vale mais que dez de informação.
- Gasto fora da área ou em homônimo geográfico é desperdício crítico.
- Lance automático só com conversão confiável e volume suficiente; antes disso, controle manual.
- Campanha de marca se justifica quando há concorrência na própria marca ou quando o clique iria para um intermediário com comissão; caso contrário, avaliar com dados.
- Performance Max só depois de a pesquisa provar custo por pedido e com conversão confiável.
- CTR e cliques são apoio; decide custo por pedido confirmado.

## 10. Indicadores

| Indicador | Fórmula | Leitura correta | Armadilha comum |
|---|---|---|---|
| Custo por pedido confirmado | investimento ÷ pedidos confirmados atribuídos | Decide a campanha | Contar clique no botão como pedido |
| Taxa de conversão | conversões ÷ cliques | Qualidade da intenção e da página | Conversões duplicadas |
| Parcela de impressões (marca) | impressões ÷ impressões elegíveis | Proteção da marca | Pagar caro por marca sem concorrência |
| Gasto em termos sem intenção | custo de termos irrelevantes ÷ custo total | Desperdício | Não revisar termos semanalmente |
| Avaliações no Business Profile | contagem e nota | Prova social local | Pedir avaliação com incentivo |

**Indicador de negócio a que esta Skill responde:** custo por pedido confirmado vindo do Google frente ao teto da margem.

## 11. Formato dos entregáveis

Bloco ENTREGA (`templates/specialist-delivery.md`) com:

- **Checklist do Business Profile** (item, situação, ação, responsável).
- **Mapa de intenções** e **grupos de anúncios** com palavras-chave e correspondência.
- **Lista de negativas** com o motivo de cada bloco.
- **Estrutura de campanha** em `templates/campaign-brief.md`.
- **Geografia, programação, conversão e lance**, com justificativa.
- **Anúncios de referência** e recursos.
- **Lógica de orçamento** e **plano de testes**.

## 12. Regras de segurança

- Nível máximo de ação: Preparar alteração.
- Nunca anunciar área ou disponibilidade não confirmada.
- Termos de concorrentes só dentro das políticas; nunca usar marca de terceiros no texto do anúncio.
- Avaliações: pedir só a clientes reais, sem incentivo e sem filtrar quem vai avaliar, conforme as políticas do Google.

## 13. Critérios de qualidade

- [ ] Business Profile tratado antes de verba.
- [ ] Toda palavra-chave tem intenção de compra justificada.
- [ ] Negativas cobrem intenções sem compra e homônimos geográficos.
- [ ] Geografia dentro da área confirmada e opção de local justificada.
- [ ] Estratégia de lance compatível com o volume de conversões.
- [ ] Orçamento como fórmula ou com dados de origem.

## 14. Referências técnicas atualizadas

| Fonte | Tema | URL | Verificado em |
|---|---|---|---|
| Ajuda do Google Ads | Opções avançadas de local (Presença; Presença ou interesse) | https://support.google.com/google-ads/answer/1722038 | 2026-12-12 |
| Ajuda do Google Ads | Segmentação geográfica | https://support.google.com/google-ads/answer/2453995 | 2026-12-12 (página localizada) |
| Especificação PGI, item 2.2 | Conhecimentos e capacidades exigidos | `PROJETO-PGI.txt` | 2026-12-12 |

Antes de cada plano, conferir na documentação oficial estratégias de lance, tipos de campanha e políticas de marca, e registrar a data da consulta na entrega.
