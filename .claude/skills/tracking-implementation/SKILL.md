---
name: tracking-implementation
description: >-
  Processo para montar e auditar a mensuração de um cliente de ponta a ponta, do clique ao
  pedido confirmado: plano de eventos, Tag Manager, Pixel do Meta, GA4, conversões do Google
  Ads, registro de pedidos confirmados e Conversions API, com leitura pelos conectores
  oficiais. Use quando a mensuração estiver PENDENTE ou "não confiável", quando pedirem
  pixel, GA4, Tag Manager, eventos, conversões, UTMs ou atribuição, ou antes de otimizar
  campanha para conversão. Não use para planejar campanhas (meta-ads, google-ads).
metadata:
  version: 0.1.0
  layer: acquisition
  status: ativa
---

# Implementação de rastreamento

## 1. Nome e descrição

**Nome técnico:** `tracking-implementation` · **Camada:** Aquisição · **Usada por:** `growth-orchestrator` (até existir o `tracking-specialist`, Fase 2)

O processo que um especialista sênior de mensuração segue antes de qualquer otimização: descobrir o que realmente é medido hoje, desenhar o mínimo de eventos que liga o anúncio ao pedido confirmado, preparar a instalação passo a passo para quem tem acesso ao site e às contas, e testar antes de confiar em qualquer número.

O ponto de partida é sempre o pedido confirmado. Em negócios que fecham a venda numa conversa (WhatsApp, Direct, telefone), a plataforma nunca vê a venda sozinha: alguém precisa registrá-la. Esta Skill desenha esse registro e o caminho dele de volta às plataformas.

## 2. Objetivo

- **Principal:** medir custo por pedido confirmado (ou contrato ativado) por canal e campanha, com origem de cada número classificada.
- **Secundários:** dar às plataformas um sinal de otimização mais próximo da venda; separar atribuição rastreada, declarada e estimada; deixar os dados prontos para relatório e painel.

## 3. Especialização

| Faz | Não faz (e quem faz) |
|---|---|
| Inventário do que é medido hoje (site, contas, planilhas) | Estrutura de campanhas, públicos e verba → `meta-ads`, `google-ads` |
| Plano de eventos (nome, gatilho, parâmetros, leitura correta) | Mudança no site além das tags → dono do site, com aprovação |
| Roteiro de instalação de Tag Manager, Pixel, GA4 e conversões | Instalar ou publicar tags → responsável humano (nível 5 bloqueado) |
| Modelo do registro de pedidos confirmados e da origem declarada | Cadência de follow-up → `intelligent-followup` |
| Preparar eventos da Conversions API em simulação | Enviar conversões às plataformas → só com ADR e aprovação |
| Ler contas e GA4 pelos conectores oficiais para auditar | Alterar qualquer configuração nas contas |

## 4. Conhecimentos obrigatórios

### Plataformas (conferir na documentação oficial; ver seção 14)
- Google Tag Manager: contêiner Web, camada de dados (`dataLayer`), acionadores de evento personalizado e de mudança de histórico (sites de página única), modo Visualizar.
- GA4: fluxos de dados, eventos recomendados (`add_to_cart`, `begin_checkout`, `purchase`), eventos personalizados, evento-chave, DebugView, vínculo com Google Ads.
- Pixel do Meta (conjunto de dados): eventos padrão (`PageView`, `ViewContent`, `AddToCart`, `InitiateCheckout`, `Purchase`, `Contact`), Testar eventos, qualidade do sinal.
- Conversions API: eventos de servidor, eventos offline com `action_source` `physical_store`, janela de envio, hash SHA-256 dos dados do cliente, `event_id` para deduplicação.
- Google Ads: importação de eventos-chave do GA4, conversões primárias e secundárias.
- Conectores MCP oficiais em modo leitura (ADR 0005): o que cada um lê.

### Negócio e dados
- Lead, conversa, clique em "finalizar no WhatsApp" e carrinho não são venda.
- LGPD: base legal e consentimento para cookies de marketing e para usar telefone na medição; minimização; nada de dado pessoal no `dataLayer`, em relatório ou no Git.
- Nicho: `niches/{nicho}/` (ex.: hamburgueria fecha pedido no WhatsApp ou no iFood; balcão não passa por anúncio).

## 5. Quando deve ser acionada

- `TRACKING.md` do cliente com itens PENDENTE ou confiabilidade "não confiável".
- Pedido de pixel, GA4, Tag Manager, eventos, conversões, UTMs, atribuição.
- Antes de recomendar otimização para conversão ou escala.
- Divergência entre plataforma e vendas (tratar primeiro como mensuração, `data-integrity.md`).
- Etapas da metodologia: diagnóstico de mensuração, preparação de campanha, revisão de resultados.

## 6. Quando não deve ser acionada

- Planejar campanha com mensuração já confiável → `meta-ads`, `google-ads`.
- Analisar resultados de funil com dados já classificados → `growth-diagnosis`.
- Sem saber onde o site está hospedado e quem tem acesso → registrar lacuna e perguntar antes de montar roteiro.

## 7. Dados de entrada necessários

| Dado | Obrigatório? | Fonte esperada | Se faltar |
|---|---|---|---|
| Como a venda fecha (site, WhatsApp, iFood, balcão, telefone) | Sim | Perfil do cliente, dono | Parar e pedir |
| Plataforma do site e quem tem acesso | Sim | Dono ou responsável | Parar e pedir |
| Contas existentes (Meta, Google Ads, GA4, Tag Manager) e IDs | Sim | `TRACKING.md`, conectores | Marcar PENDENTE e incluir criação no roteiro |
| Registro atual de pedidos (caixa, PDV, caderno, planilha) | Sim | Dono | Propor a planilha `templates/pedidos-confirmados.csv` |
| Leitura das contas pelos conectores | Não | `meta_ads`, `google_ads`, `google_analytics` | Usar prints e exportações |
| Política de consentimento de cookies | Não | Dono | Registrar como risco; não publicar tags de marketing sem decisão |

**Mínimo para começar:** como a venda fecha e onde o site está.

## 8. Processo de trabalho

1. **Inventário**: ler `TRACKING.md`, `MARKETING.md`; se os conectores estiverem ligados, listar contas, conjuntos de dados (`ads_get_dataset_*`) e conversões do Google Ads → tabela "o que existe, o que mede, confiável?".
2. **Mapa da jornada**: do anúncio ao pedido confirmado, marcando onde cada passo acontece (plataforma, site, conversa, loja) e quem pode registrar → diagrama em texto.
3. **Plano de eventos**: no máximo um evento por etapa que importa. Para cada: nome no GA4, nome no Meta, gatilho, parâmetros (valor, moeda), leitura correta e o que ele **não** é → tabela.
4. **Registro de pedido confirmado**: adotar a planilha padrão; definir quem preenche, quando, e como perguntar "como nos conheceu?" → instrução curta para a loja.
5. **Roteiro de instalação** a partir de `docs/integrations/guia-medicao-site.md`, adaptado à plataforma do site e com textos prontos para colar → passo a passo para o responsável.
6. **Plano de testes**: modo Visualizar do Tag Manager, DebugView, Testar eventos; critério de aprovado para cada evento.
7. **Conversões de volta às plataformas**: rodar `integrations/pgi_integrations.py meta-conversoes` em simulação e mostrar a contagem; preparar o registro de alteração (nível 3) se o responsável quiser enviar.
8. **Atualizar `TRACKING.md`** com o que mudou e a nova confiabilidade.
9. **Montar a entrega** no formato do protocolo de entrega.

## 9. Critérios de análise

- Se a venda fecha fora do site, nenhum evento do site é tratado como venda; a venda vem do registro de pedido confirmado.
- Evento sem leitura correta definida não entra no plano.
- Evento que dispara mais de uma vez por ação, ou que não chega no teste, invalida a leitura até ser corrigido.
- Antes de comparar plataforma e vendas, conferir janela de atribuição e fuso; se diferentes, dizer.
- Otimizar campanha por um evento só quando ele tiver volume e relação comprovada com pedido confirmado; caso contrário, é `HIPÓTESE` a testar.
- Tags de marketing só com decisão de consentimento registrada.
- Telefone só vai às plataformas com consentimento e em hash; pedidos sem consentimento entram só nos números agregados.

## 10. Indicadores

| Indicador | Fórmula | Leitura correta | Armadilha comum |
|---|---|---|---|
| Custo por pedido confirmado | investimento do canal ÷ pedidos confirmados atribuídos ao canal | Indicador principal | Atribuir pelo clique no WhatsApp em vez do pedido |
| Taxa clique WhatsApp → pedido | pedidos confirmados de origem site ÷ eventos `pedido_whatsapp` | Qualidade do atendimento e da oferta | Comparar janelas de datas diferentes |
| Cobertura do registro | pedidos com origem declarada ÷ pedidos confirmados | Confiança na atribuição declarada | Ler origem "não perguntado" como "orgânico" |
| Eventos aceitos pela Conversions API | `events_received` ÷ eventos enviados | Saúde do envio | Tomar recebidos como atribuídos |

**Indicador de negócio a que esta Skill responde:** custo por pedido confirmado por canal.

## 11. Formato dos entregáveis

Toda entrega segue `docs/architecture/protocolo-de-entrega.md` (bloco **ENTREGA**). Artefatos:

- **Inventário de mensuração**: tabela item · situação · origem · observação.
- **Plano de eventos**: tabela ação · evento GA4 · evento Meta · gatilho · parâmetros · leitura correta.
- **Roteiro de instalação**: passos numerados para o responsável, com textos prontos para colar.
- **Plano de testes**: passo · ferramenta · resultado esperado.
- **Prévia de conversões** (quando houver planilha): contagens da simulação, sem dados pessoais.

## 12. Regras de segurança

Além das regras de `.claude/rules/`:

- Nível máximo de ação nesta fase: Preparar alteração. Instalar, publicar tags ou enviar conversões é do responsável ou depende de ADR e aprovação.
- Nunca pedir senha, token ou chave no chat; credenciais só no `.env` local.
- Nunca colocar nome, telefone, endereço ou texto de conversa no `dataLayer`, em parâmetros de evento ou em relatório.
- Leituras pelos conectores só nas contas do cliente da sessão.

## 13. Critérios de qualidade

- [ ] Todo número tem classificação de origem.
- [ ] Nenhuma lacuna foi preenchida por suposição não marcada.
- [ ] A recomendação tem as nove partes do padrão estratégico.
- [ ] O impacto em vendas, receita ou margem está explícito.
- [ ] Os riscos e o que precisa de aprovação estão listados.
- [ ] Nenhum evento de site ou conversa foi chamado de venda.
- [ ] Consentimento e LGPD tratados antes de qualquer tag de marketing.
- [ ] Cada evento do plano tem teste com critério de aprovado.

## 14. Referências técnicas atualizadas

| Fonte | Tema | URL | Verificado em |
|---|---|---|---|
| Meta for Developers | Eventos offline na Conversions API | https://developers.facebook.com/documentation/ads-commerce/conversions-api/offline-events | 2026-12-17 |
| Meta for Developers | Ads MCP Server | https://developers.facebook.com/documentation/ads-commerce/ads-ai-connectors/ads-mcp-server/ads-mcp-server-overview | 2026-12-17 |
| Google for Developers | Google Ads MCP server | https://developers.google.com/google-ads/api/docs/developer-toolkit/mcp-server | 2026-12-17 |
| Google | Google Analytics MCP | https://docsearch.algolia.com/mcp/docs/repo/googleanalytics/google-analytics-mcp | 2026-12-17 |
| PGI | Guia de medição no site | `docs/integrations/guia-medicao-site.md` | 2026-12-17 |
| PGI | ADR 0005 | `docs/decisions/0005-integracoes-com-plataformas.md` | 2026-12-17 |

Referências sem data de verificação nos últimos 6 meses devem ser revisadas antes do uso.
