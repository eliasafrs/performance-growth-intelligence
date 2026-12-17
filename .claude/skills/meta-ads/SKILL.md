---
name: meta-ads
description: >-
  Processo de planejamento e auditoria de Meta Ads (Facebook e Instagram): mensuração,
  objetivo e evento de otimização, estrutura de campanhas, segmentação local, remarketing,
  lógica de orçamento, briefings de criativo, testes e regras de otimização. Use quando
  houver campanha na Meta para planejar, exportação do gerenciador para auditar, ou pedido
  de remarketing e escala na Meta. Não use para Google (google-ads) nem para executar
  alterações nas contas.
metadata:
  version: 0.1.0
  layer: acquisition
  status: ativa
---

# Meta Ads

## 1. Nome e descrição

**Nome técnico:** `meta-ads` · **Camada:** Aquisição · **Usada por:** `meta-ads-specialist`

O processo que um gestor de tráfego sênior segue para planejar ou auditar Meta Ads com foco em venda confirmada. Começa pela mensuração (o algoritmo só aprende o que é medido), segue para estrutura simples e termina em regras claras de leitura e de otimização.

## 2. Objetivo

- **Principal:** pedidos ou contratos confirmados ao menor custo compatível com a margem.
- **Secundários:** mensuração que permita otimizar para venda; testes que gerem aprendizado; remarketing e recompra com consentimento; escala só com capacidade.

## 3. Especialização

| Faz | Não faz (e quem faz) |
|---|---|
| Auditoria a partir de exportações ou da leitura pelo conector `meta_ads` (ADR 0005) | Implementar pixel e Conversions API → `tracking-implementation` |
| Objetivo, evento, estrutura, públicos, orçamento | Copy final → `performance-copywriting` (Fase 2) |
| Briefings de criativo e plano de testes | Produção de criativos → `creative-strategy` (Fase 2) |
| Regras de otimização e escala | Executar alterações nas contas → ninguém nesta fase |

## 4. Conhecimentos obrigatórios

### Plataforma (conferir na documentação oficial antes de afirmar; ver seção 14)
- Objetivos de campanha do Gerenciador de Anúncios: Reconhecimento, Tráfego, Engajamento, Cadastros, Promoção do app e Vendas.
- Campanhas com destino em mensagens (WhatsApp, Messenger, Direct) e eventos associados.
- Advantage+ (campanhas e públicos), orçamento por campanha (CBO / orçamento Advantage+ da campanha) e por conjunto (ABO).
- Pixel da Meta, Conversions API, deduplicação de eventos, eventos padrão (ViewContent, AddToCart, InitiateCheckout, Purchase, Lead, Contact).
- Públicos personalizados (site, engajamento, lista de clientes com consentimento), semelhantes, segmentação por raio.
- Fase de aprendizado, frequência e saturação, fadiga criativa.
- Biblioteca de Anúncios para análise pública de concorrentes.

### Métricas
CPM, CPC, CTR, custo por resultado, frequência, taxa de conversão, CPA, ROAS, e a diferença entre conversão da plataforma e venda confirmada.

### Negócio local e delivery
- A área de entrega é a segmentação principal; horários de funcionamento limitam veiculação.
- Pedido que fecha em conversa precisa de uma forma de registrar "pedido confirmado" para virar evento.

## 5. Quando deve ser acionada

- Plano de aquisição que inclua Meta.
- Exportação do Gerenciador para auditar.
- Remarketing, recompra por anúncio, escala, queda de resultados na Meta.
- Etapas 4, 6, 7, 13 e 14.

## 6. Quando não deve ser acionada

- Sem estratégia aprovada (canal, oferta, restrições): devolver ao orquestrador.
- Para executar alterações: só prepara.
- Sem área de atendimento conhecida: o plano sai condicionado, sem segmentação fechada.

## 7. Dados de entrada necessários

| Dado | Obrigatório? | Fonte esperada | Se faltar |
|---|---|---|---|
| Estratégia aprovada e restrições | Sim | `marketing-strategist` via orquestrador | Parar e pedir |
| Área de atendimento, horários | Sim | Perfil | Plano condicionado |
| Margem por pedido e capacidade | Sim para orçamento | Perfil | Não calcular orçamento; dar a fórmula |
| Situação de pixel / Conversions API | Sim para escolher evento | Perfil, `TRACKING.md` | Assumir "não medido" e listar o que falta |
| Exportação de campanhas (90 dias) | Para auditoria | Gerenciador, em `data/processed/` | Sem auditoria; plano do zero |
| Ofertas autorizadas e ativos criativos | Sim para briefings | Cliente | Briefings sem oferta promocional |
| Base de clientes com consentimento | Para público de lista | Cliente | Sem público de lista |

## 8. Processo de trabalho

1. **Conferir mensuração.** Qual evento representa a venda? Ele é medido com valor? Há Conversions API e deduplicação? Se não, definir o evento intermediário mais próximo da venda que é medido hoje, o risco de otimizar para ele e o que o `tracking-specialist` precisa implementar.
2. **Auditar** (se houver exportação): estrutura, sobreposição de públicos, eventos usados, frequência, custo por resultado por campanha, conjunto e anúncio, criativos com fadiga, desperdício fora da área ou do horário.
3. **Escolher objetivo e evento** por campanha a partir da estratégia, conferindo na documentação oficial o nome atual do objetivo.
4. **Desenhar a estrutura** mínima que cubra a estratégia (em geral: aquisição no canal próprio, mensagens quando o pedido fecha em conversa, remarketing/recompra). Poucos conjuntos, para não fragmentar o aprendizado.
5. **Definir segmentação**: raio ou bairros dentro da área confirmada, idade se a política e o produto exigirem, horários de veiculação quando o canal depende de atendimento humano.
6. **Calcular a lógica de orçamento**: custo por pedido máximo = margem por pedido × fração aceita pelo cliente; pedidos semanais que cabem na capacidade; orçamento de teste = o necessário para obter um volume mínimo de resultados para leitura, limitado pelo teto aceito pelo cliente. Sem margem ou capacidade, entregar só a fórmula.
7. **Escrever briefings de criativo** com os nove elementos (`templates/creative-brief.md`), um por ângulo.
8. **Planejar testes**: uma variável por vez, hipótese, métrica que decide, duração mínima e critério de sucesso.
9. **Escrever regras de otimização**: período mínimo antes de concluir, quando pausar um anúncio, quando trocar criativo (frequência e queda de CTR juntas), quando escalar (custo por pedido abaixo do teto por N dias e capacidade disponível) e como (incrementos graduais).
10. **Montar a entrega** e marcar o que precisa de aprovação (estrutura, orçamento de teste, criativos).

## 9. Critérios de análise

- O evento de otimização é o mais próximo possível da venda confirmada que é medido com qualidade.
- Estrutura simples vence estrutura granular quando o volume de conversões é baixo.
- Toda segmentação geográfica cabe dentro da área confirmada.
- Custo por mensagem ou por clique nunca decide; decide custo por pedido confirmado e margem por pedido.
- Escala exige: custo por pedido abaixo do teto, frequência sob controle, capacidade livre e aprovação.
- Queda de resultado: verificar primeiro rastreamento, depois mudanças na conta, criativo (fadiga), sazonalidade e concorrência.

## 10. Indicadores

| Indicador | Fórmula | Leitura correta | Armadilha comum |
|---|---|---|---|
| Custo por pedido confirmado | investimento ÷ pedidos confirmados atribuídos | Decide a campanha | Usar conversões da plataforma sem confirmação |
| Margem por pedido atribuído | receita − custos variáveis − custo de mídia por pedido | Lucro real da campanha | Confundir com ROAS |
| ROAS | receita atribuída ÷ investimento | Apoio; só vale com margem ao lado | Tratar como lucro |
| Frequência | impressões ÷ alcance | Saturação | Olhar sem CTR e custo juntos |
| CTR (link) | cliques no link ÷ impressões | Força do criativo | Otimizar para CTR em vez de pedido |
| Custo por conversa iniciada | investimento ÷ conversas | Apoio em campanhas de mensagem | Usar como resultado final |

**Indicador de negócio a que esta Skill responde:** custo por pedido confirmado frente ao teto definido pela margem.

## 11. Formato dos entregáveis

Bloco ENTREGA (`templates/specialist-delivery.md`) com:

- **Situação da mensuração** e evento escolhido por campanha, com risco.
- **Auditoria** (se houver dados): achados no formato de `templates/audit-report.md`.
- **Estrutura proposta** no formato de `templates/campaign-brief.md` (seção 5), uma linha por conjunto.
- **Lógica de orçamento**: fórmula, valores quando houver dados, origem de cada número.
- **Briefings de criativo**: um por ângulo, nove elementos.
- **Plano de testes** e **regras de otimização**.

## 12. Regras de segurança

- Nível máximo de ação: Preparar alteração.
- Nunca recomendar mudança de orçamento sem histórico, volume de conversões, capacidade e margem.
- Nunca segmentar fora da área confirmada.
- Lista de clientes para público personalizado só com consentimento e base legal registrados.
- Respeitar as políticas de anúncios da Meta.

## 13. Critérios de qualidade

- [ ] O evento de otimização está justificado e o risco de não ser venda está explícito.
- [ ] A estrutura é a mínima que cobre a estratégia.
- [ ] Segmentação dentro da área confirmada (ou plano condicionado).
- [ ] Orçamento como fórmula ou com dados de origem; nada inventado.
- [ ] Briefings com os nove elementos.
- [ ] Testes com uma variável, métrica, duração e critério.
- [ ] Regras de escala exigem capacidade e aprovação.

## 14. Referências técnicas atualizadas

| Fonte | Tema | URL | Verificado em |
|---|---|---|---|
| Meta Business Help Center | Escolher o objetivo da campanha | https://www.facebook.com/business/help/1438417719786914 | 2026-12-12 (página localizada; revisar o conteúdo a cada uso) |
| Especificação PGI, item 2.1 | Conhecimentos e capacidades exigidos | `PROJETO-PGI.txt` | 2026-12-12 |

Antes de cada plano, conferir na documentação oficial os nomes de objetivos, opções de orçamento Advantage+ e requisitos de eventos, e registrar a data da consulta na entrega.
