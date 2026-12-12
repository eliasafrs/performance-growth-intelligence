---
name: marketing-strategy
description: >-
  Processo para transformar um diagnóstico aprovado em estratégia de marketing: tese
  estratégica, posicionamento, oferta, papel de cada canal, estratégia local, metas por etapa
  do funil e restrições para os especialistas. Use quando for preciso planejar aquisição,
  decidir canais, rever oferta ou montar estratégia local antes de campanhas. Não use para
  estruturar campanhas (meta-ads, google-ads) nem cadências (intelligent-followup).
metadata:
  version: 0.1.0
  layer: acquisition
  status: ativa
---

# Marketing Strategy

## 1. Nome e descrição

**Nome técnico:** `marketing-strategy` · **Camada:** Aquisição · **Usada por:** `marketing-strategist`

A ponte entre o diagnóstico e a execução. Responde a quatro perguntas antes de qualquer campanha: **para quem**, **com qual oferta**, **por qual canal** e **medido como**. O resultado é uma estratégia curta, que os especialistas conseguem seguir sem reinterpretar, e que deixa explícito o que depende de dados que ainda faltam.

## 2. Objetivo

- **Principal:** uma estratégia que aumente pedidos ou contratos com margem positiva, dentro da capacidade do cliente.
- **Secundários:** reduzir dependência de canais caros (marketplaces, intermediários) quando a margem justificar; criar ativos próprios (base de clientes com consentimento, presença local, prova social); dar restrições claras aos especialistas.

## 3. Especialização

| Faz | Não faz (e quem faz) |
|---|---|
| Tese estratégica e posicionamento | Estrutura de campanha e segmentação fina → `meta-ads`, `google-ads` |
| Avaliação da oferta (ticket, recorrência, margem) | Cálculo financeiro detalhado (LTV, payback) → `financial-analysis` (Fase 3) |
| Papel e prioridade de cada canal | Cadências e mensagens → `intelligent-followup` |
| Estratégia local (área, horário, busca, mapas, prova social) | Pesquisa aprofundada de concorrentes → `competitor-research` (Fase 5) |
| Metas por etapa e restrições | Implementação de rastreamento → `tracking-implementation` (Fase 2) |

## 4. Conhecimentos obrigatórios

### Estratégia
- Proposta de valor, posicionamento e diferenciação real (o que o cliente tem e consegue provar).
- Estágios de consciência e intenção de compra; demanda existente (busca) versus demanda criada (redes sociais).
- AARRR (aquisição, ativação, receita, retenção, indicação) aplicado ao negócio.

### Oferta e economia
- Alavancas de ticket médio (combos, adicionais, upgrade) e de recorrência.
- Margem de contribuição por canal: comissão de marketplace, taxa de entrega, custo de atendimento.
- Custo por pedido máximo aceitável = margem de contribuição por pedido × fração da margem que o cliente aceita investir em aquisição (a fração vem do cliente).

### Canais
- Canal próprio (site, WhatsApp, base de clientes) versus marketplace (alcance com comissão) versus mídia paga (demanda comprada) versus local/orgânico (Business Profile, avaliações, perfil social).
- Papel de cada canal no funil e como um alimenta o outro (ex.: marketplace como canal de descoberta e o canal próprio como canal de recompra).

### Local
- Área de atendimento como restrição principal de mídia; horários de funcionamento e pico; presença em mapas; prova social.

## 5. Quando deve ser acionada

- Depois de um diagnóstico aprovado, para planejar aquisição.
- Quando o cliente quer reduzir dependência de um canal, aumentar ticket ou recorrência.
- Quando as recomendações dos especialistas de canal não têm um norte comum.
- Etapas 2, 3 e 4 da metodologia.

## 6. Quando não deve ser acionada

- Sem diagnóstico: primeiro `growth-diagnosis`.
- Para ajustes táticos de uma campanha existente → especialista do canal.
- Para decidir orçamento em reais sem margem e capacidade conhecidas: a Skill entrega a lógica e as condições, não o valor.

## 7. Dados de entrada necessários

| Dado | Obrigatório? | Fonte esperada | Se faltar |
|---|---|---|---|
| Diagnóstico aprovado (gargalo, funil) | Sim | Entrega do `growth-orchestrator` | Parar e pedir |
| Perfil do cliente | Sim | `clients/{cliente}/` | Parar e pedir onboarding |
| Conhecimento do nicho | Sim | `niches/{nicho}/` | Seguir com cautela e marcar |
| Produtos, preços e margem | Sim para estratégia de oferta | Perfil | Estratégia de oferta fica condicionada |
| Participação de cada canal nas vendas | Sim para mix de canais | Perfil, relatórios | Mix de canais fica como hipótese |
| Área de atendimento e horários | Sim para estratégia local | Perfil | Estratégia local fica condicionada |
| Capacidade operacional | Sim para metas de volume | Perfil | Metas de volume não são fixadas |
| Ofertas autorizadas | Sim para recomendar promoções | Cliente | Só oferta sem desconto |
| Fontes públicas (site, perfis, mapas) | Não | Web | Registrar como `PÚBLICO` com data |

## 8. Processo de trabalho

1. **Ler o contexto**: diagnóstico, perfil, nicho, restrições do pedido.
2. **Escrever a tese estratégica** em três frases: onde está o dinheiro que falta, por que ele não está vindo e qual é a jogada.
3. **Definir público e proposta de valor**: quem são os compradores com maior valor, o que os faz escolher este negócio, que prova existe.
4. **Avaliar a oferta**: itens que puxam ticket, itens de maior margem, lacunas (ex.: combos que não aparecem para o cliente final), ofertas autorizadas.
5. **Montar o mapa de canais**: para cada canal, papel, prioridade (1 a 3), métrica que decide e condição para receber verba.
6. **Desenhar a estratégia local**: área, horários, presença em buscas e mapas, prova social, consistência de informações entre canais.
7. **Fixar metas por etapa** a partir da meta do cliente e do funil; sem dados, deixar a meta como fórmula e listar o que falta.
8. **Listar restrições para os especialistas**: área, horário, capacidade, margem mínima, ofertas autorizadas, eventos que contam como venda.
9. **Escrever os briefings** para Meta Ads, Google Ads e follow-up: pergunta, contexto, restrições, métrica que decide.
10. **Montar a entrega** no protocolo, com hipóteses, riscos e próxima ação.

## 9. Critérios de análise

- A estratégia começa no cliente e na oferta, não no canal.
- Todo canal tem uma métrica que decide ligada a venda ou margem (custo por pedido, margem por pedido, recompra), nunca alcance ou cliques.
- Se a margem de um canal é menor que a de outro, a estratégia diz como deslocar pedidos sem perder volume total, e com que risco.
- Ações sem verba (presença local, cardápio completo, prova social, informações claras) vêm antes de mídia paga quando resolvem parte do gargalo.
- Nada que aumente demanda acima da capacidade conhecida.
- Toda suposição vira `HIPÓTESE` com teste.

## 10. Indicadores

| Indicador | Fórmula | Leitura correta | Armadilha comum |
|---|---|---|---|
| Participação do canal próprio | pedidos próprios ÷ pedidos totais | Mede dependência de intermediários | Comparar meses com mix de dias diferente |
| Margem por pedido por canal | receita − custos variáveis do canal | Decide para onde deslocar pedidos | Esquecer comissão ou taxa de entrega |
| Ticket médio | receita ÷ pedidos | Efeito de combos e adicionais | Promoções inflando ou derrubando sem margem |
| Taxa de recompra | clientes com 2+ pedidos ÷ clientes no período | Valor da base própria | Medir em janela curta demais |
| Custo por pedido máximo aceitável | margem por pedido × fração aceita pelo cliente | Teto para os especialistas de mídia | Usar ticket em vez de margem |

**Indicador de negócio a que esta Skill responde:** margem total gerada no período (pedidos × margem por pedido).

## 11. Formato dos entregáveis

Bloco ENTREGA (`templates/specialist-delivery.md`) com estes artefatos:

**Tese estratégica** (três frases).

**Mapa de canais**
| Canal | Papel | Prioridade | Métrica que decide | Condição para receber verba |
|---|---|---|---|---|

**Estratégia local**: área, horários, presença em mapas e buscas, prova social, consistência de informações (checklist).

**Metas por etapa**
| Etapa | Meta | Fórmula | Origem dos dados | Prazo |
|---|---|---|---|---|

**Restrições para os especialistas** (lista objetiva).

**Briefings** para `meta-ads-specialist`, `google-ads-specialist` e `followup-specialist`.

## 12. Regras de segurança

- Nível máximo de ação: Recomendar.
- Ofertas novas são recomendações para o cliente aprovar, nunca fatos.
- Afirmações sobre concorrentes e mercado: `PÚBLICO` com fonte e data, ou `HIPÓTESE`.

## 13. Critérios de qualidade

- [ ] A tese cabe em três frases e responde ao gargalo diagnosticado.
- [ ] Todo canal tem métrica de negócio que decide.
- [ ] Ações sem verba foram consideradas antes de mídia.
- [ ] Metas respeitam a capacidade conhecida ou ficam condicionadas.
- [ ] Restrições para os especialistas estão explícitas.
- [ ] Todo número tem origem; toda suposição é hipótese com teste.

## 14. Referências técnicas atualizadas

| Fonte | Tema | Local | Verificado em |
|---|---|---|---|
| Especificação PGI, itens 4.2, 5 e 14 | Growth, nichos, metodologia | `PROJETO-PGI.txt` | 2026-12-12 |
| Conhecimento do nicho | Hamburgueria | `niches/hamburgueria/` | 2026-12-12 |
| Padrões de marketing | Princípios | `.claude/rules/marketing-standards.md` | 2026-12-12 |
