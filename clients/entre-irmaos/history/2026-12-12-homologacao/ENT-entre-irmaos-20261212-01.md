---
tipo: ENTREGA
id: ENT-entre-irmaos-20261212-01
responde_a: PED-entre-irmaos-20261212-01
cliente: entre-irmaos
especialista: growth-orchestrator (Skill growth-diagnosis)
status: parcial
confianca: baixa
nivel_de_acao: analisar
requer_aprovacao: nao
depende_de: []
---

## Resumo executivo
Não há nenhum número de pedidos, ticket, margem ou mensuração: **nenhuma etapa do funil pode ser declarada gargalo**; todas são pontos cegos. O que existe são fatos públicos do site que apontam fricção no canal próprio: horário e área de entrega ocultos (toda compra começa com uma pergunta no WhatsApp), cardápio só com hambúrgueres (sem combos, bebidas, adicionais) e nenhuma prova social. A hipótese priorizada é **H1: fricção entre descoberta e pedido no canal próprio**, seguida de **H3: ticket limitado pelo cardápio incompleto**. As duas se corrigem sem verba. Pré-condição de tudo: **mensurar pedido confirmado por canal**. Antes disso, qualquer custo por pedido é impossível de medir e nenhuma verba de mídia se justifica.

## 1. Contexto
- **Pergunta (PED-01):** em que etapa do funil está o maior limitador de pedidos confirmados com margem, e que dados faltam para confirmar.
- **Objetivo de negócio proposto:** pedidos e receita no canal próprio (site + WhatsApp), medidos pelo caixa · `HIPÓTESE` · `GOALS.md` · 2026-12-12 (a confirmar com o dono, pergunta 12).
- **Métrica de negócio:** pedidos confirmados (pagos ou entregues, a definir com o dono) por canal; margem por pedido.
- **Período:** nenhum (sem dados). Rodada 0.
- **Restrições:** capacidade operacional e financeira desconhecidas → nenhuma conclusão sobre escala.

## 2. Diagnóstico

### Funil do período
| Etapa | Volume | Origem | Taxa para a próxima | Custo por etapa | Situação |
|---|---|---|---|---|---|
| Descoberta (iFood, Maps, Instagram, indicação) | sem dado | — | sem dado | sem dado (investimento atual desconhecido) | Ponto cego |
| Visita ao site / conversa iniciada no WhatsApp | sem dado | — | sem dado | — | Ponto cego |
| Cardápio visto | sem dado | — | sem dado | — | Ponto cego · fricção pública: só hambúrgueres têm itens |
| Itens no carrinho do site | sem dado | — | sem dado | — | Ponto cego |
| Pedido enviado no WhatsApp | sem dado | — | sem dado | — | Ponto cego · fricção pública: área e horário só por conversa |
| Pedido confirmado / pago | sem dado | — | sem dado | — | Ponto cego · ninguém registra (ou não se sabe se registra) |
| Entregue | sem dado | — | sem dado | — | Ponto cego |
| Recompra | sem dado | — | sem dado | — | Ponto cego · base e consentimento desconhecidos |

### Mensuração
**Não confiável.** Não se sabe se há pixel, GA4, GTM, UTMs, registro de pedido confirmado nem pergunta de origem ("como nos conheceu") · `TRACKING.md` · 2026-12-12. Como o pedido fecha no WhatsApp, mesmo um pixel perfeito no site só mediria clique para o WhatsApp, não venda. Este é o primeiro gargalo a resolver antes de qualquer conclusão de performance (regra da Skill: mensuração antes de performance).

### Hipóteses de gargalo (H1 a H5), priorizadas
| Prioridade | Hipótese | Etapa | Evidência disponível | Nível | Corrige com verba? | Como confirmar |
|---|---|---|---|---|---|---|
| **1** | **H1. Fricção no canal próprio:** horário e área de entrega não publicados obrigam uma conversa antes de cada pedido; quem decide em minutos desiste ou vai para o iFood | Visita → pedido | Site não publica horário nem área e manda confirmar no WhatsApp · `PÚBLICO` · site · 2026-12-12 | Hipótese (fato da fricção é público; o efeito em pedidos não é medido) | Não | P10 (processo no WhatsApp) + contagem de 7 dias: conversas que só perguntam área/horário ÷ conversas iniciadas; e quantas viram pedido |
| **2** | **H3. Ticket limitado pelo cardápio:** combos, porções, bebidas, sobremesas e adicionais sem itens no site; o carrinho só vende o lanche | Cardápio → itens | Abas vazias · `PÚBLICO` · site · 2026-12-12. Bebida só aparece como "sabor nas observações" · `PÚBLICO` · site (cardápio) · 2026-12-12 | Hipótese | Não | P3 (ticket por canal) + P7 (itens existentes); comparar ticket do site × iFood se o iFood mostra o cardápio completo |
| **3** | **H2. Conversas sem retomada:** conversas iniciadas que não viram pedido e não recebem nova mensagem no mesmo turno; tempo de resposta no pico | Conversa → pedido | Nenhuma. Processo de atendimento `PENDENTE` · `SALES.md` | Hipótese (ponto cego) | Não | P10 + amostra de conversas de 1 semana (contagem agregada, sem dados pessoais): tempo até a primeira resposta (mediana), conversas sem pedido, conversas retomadas |
| **4** | **H4. Pouca visibilidade local e prova social:** Business Profile não verificado, nenhuma avaliação no site, dois Instagrams em circulação, homônimo "Itaim" (Bibi) diluindo buscas | Descoberta | Seção de avaliações "em breve"; dois @ em circulação; Vila Itaim × Itaim Bibi · `PÚBLICO` · site · 2026-12-12 | Hipótese | Parcialmente (Business Profile e avaliações são sem verba) | Pendência do PGI: ler Business Profile, Instagram e loja do iFood (nota, avaliações); P1 e P9 |
| **5** | **H5. Dependência do iFood:** a maior parte dos pedidos vem do iFood, com comissão; o canal próprio é pequeno, e a margem total fica comprimida | Mix de canais | Loja no iFood citada no site · `PÚBLICO` · site · 2026-12-12. Proporção desconhecida | Hipótese | Não diretamente (exige H1/H3/H2 resolvidas para o canal próprio converter) | P2 (pedidos por canal) + P4 (margem por canal) |

**Por que H1 e H3 vêm antes:** são as únicas com fricção observável publicamente, se corrigem sem verba e sem risco, e qualquer tráfego pago futuro passaria por elas. Se não forem corrigidas, mídia paga para o canal próprio paga pela fricção. **H5 é o enquadramento estratégico**, não uma etapa: só se confirma com P2/P4 e não se corrige sozinha.

**Gargalo principal:** não declarado (nenhuma etapa tem dado). Hipótese priorizada: H1 · evidência: hipótese.
**Gargalos secundários:** H3, H2. **Pontos cegos:** todas as etapas; mensuração.
**Escala:** bloqueada (capacidade e margem desconhecidas).

## 3. Dados utilizados
| Dado | Valor | Origem | Fonte | Período |
|---|---|---|---|---|
| Canais de pedido | iFood, WhatsApp, carrinho do site → WhatsApp | PÚBLICO | site entreirmaosburguer.com.br | 2026-12-12 |
| Hambúrgueres e faixa de preço | 10 itens, R$ 25,90 a R$ 52,90 | PÚBLICO | site (cardápio) | 2026-12-12 |
| Abas de combos, porções, bebidas, sobremesas, adicionais | Sem itens nem preços | PÚBLICO | site (cardápio) | 2026-12-12 |
| Horário e área de entrega | Não publicados ("confirmar pelo WhatsApp") | PÚBLICO | site | 2026-12-12 |
| Avaliações no site | Seção "em breve" | PÚBLICO | site (início) | 2026-12-12 |
| Instagram | Dois perfis em circulação | PÚBLICO | site; especificação PGI | 2026-12-12 |
| Localização | Vila Itaim, Zona Leste (distrito do Itaim Paulista, a confirmar pelo CEP) | PÚBLICO | site (contato); ruacep.com.br | 2026-12-12 |
| Pedidos, ticket, margem, capacidade, área, mensuração | PENDENTE | — | `PROFILE.md` | — |

## 4. Recomendações
| # | Recomendação | Plano de execução | Recursos | Nível de ação | Requer aprovação? |
|---|---|---|---|---|---|
| 1 | Tratar mensuração de pedido confirmado por canal como pré-condição de qualquer verba | Encaminhar ao marketing-strategist (PED-02) como restrição; análise preliminar de tracking pelo orquestrador ("sem especialista ativo") | Dono/equipe para registrar pedidos | analisar | não (nesta etapa) |
| 2 | Levar H1 e H3 à estratégia como as primeiras alavancas sem verba | PED-02 com H1/H3 no contexto | — | analisar | não |
| 3 | Enviar as 12 perguntas da primeira rodada ao dono | `OPEN-QUESTIONS.md` P1–P12 | Eliasaf | analisar | não |
| 4 | Coletar uma semana de contagem agregada (pedidos por canal, conversas iniciadas, conversas que viraram pedido, tempo até a primeira resposta) | Planilha simples preenchida pela loja; sem nomes nem telefones | Equipe da loja, ~5 min por turno (`HIPÓTESE`) | analisar | não |
| 5 | Pendências do lado do PGI: ler Business Profile, Instagram oficial, loja do iFood e código do site (pixel/GA4/GTM) | Leitura de informação pública, com fonte e data | Orquestrador | analisar | não |

## 5. Justificativas
| # | Por que | Dados que sustentam | Alternativa descartada e motivo |
|---|---|---|---|
| 1 | Pedido fecha no WhatsApp: sem registro manual ou sistema, venda não vira dado | `TRACKING.md`; `niches/hamburgueria/NICHE.md` §4 | Otimizar por clique ou conversa: viola "lead não é venda" |
| 2 | Fricção pública e corrigível sem custo | Fatos `PÚBLICO` do site | Começar por mídia: pagaria tráfego para um funil com fricção |
| 3 | Sem P2–P6 nenhum número entra no plano | `PROFILE.md` lacunas | Usar "valores típicos": proibido por `data-integrity.md` |
| 4 | Converte H1 e H2 de hipótese em dado em uma semana | Skill growth-diagnosis §9 | Esperar ferramenta de CRM: demora e custa |

## 6. Hipóteses
| Hipótese | Como testar | Métrica | Duração | Critério de sucesso |
|---|---|---|---|---|
| H1 | Contagem de conversas que perguntam área/horário; depois publicar horário e área e comparar | Conversas → pedido confirmado | 1 semana de linha de base + 2 semanas após | Aumento da conversão conversa → pedido confirmado, mesmos dias da semana |
| H3 | Ticket do canal próprio antes e depois de publicar combos, bebidas e adicionais | Ticket médio (caixa) | 2 semanas antes + 2 depois | Ticket médio maior sem queda de pedidos |
| H2 | Amostra de conversas | Mediana do tempo até a primeira resposta; % sem retomada | 1 semana | Define se follow-up no mesmo turno é prioridade |
| H4 | Leitura do Business Profile e iFood | Existência, nota, nº de avaliações (PÚBLICO) | Imediato | Define prioridade do Business Profile |
| H5 | P2 e P4 | % de pedidos e de margem por canal | Resposta do dono | Define o peso do canal próprio na estratégia |

## 7. Riscos
| Risco | Probabilidade | Impacto | Mitigação |
|---|---|---|---|
| Plano feito só com hipóteses virar recomendação de gasto | média | alto | Toda verba como fórmula condicionada a P3/P4/P5 e tracking |
| Gargalo real ser capacidade (cozinha cheia) | desconhecida | alto | Nenhuma ação de demanda antes de P5 |
| Deslocar pedidos do iFood e perder volume total | média | alto | Restrição para ENT-02: canal próprio na recompra, iFood mantido |
| Coleta manual não ser feita pela loja | média | médio | Planilha mínima, 4 colunas, por turno |

## 8. Indicadores
| Indicador | Tipo | Linha de base e origem | Meta | Prazo |
|---|---|---|---|---|
| Pedidos confirmados por canal | negócio | sem dado (P2) | após P12 | — |
| Ticket médio por canal | negócio | sem dado (P3) | após P12 | — |
| Margem por pedido por canal | negócio | sem dado (P4) | após P4 | — |
| Conversão conversa → pedido confirmado | apoio | sem dado (contagem de 7 dias) | — | — |
| Mediana do tempo até a primeira resposta | apoio | sem dado | — | — |

## 9. Próxima ação
- **O quê:** PED-02 ao marketing-strategist com H1/H3 priorizadas e mensuração como restrição · **Quem:** orquestrador · **Depende de:** portão G1 · **Quando:** nesta sessão.

## Lacunas
| Dado que falta | Impacto na recomendação | Quem pode fornecer |
|---|---|---|
| P2 pedidos por canal | Confirma H5 e define canal prioritário | Dono |
| P3 ticket por canal | Confirma H3; base do custo por pedido máximo | Dono |
| P4 margem | Bloqueia qualquer verba | Dono |
| P5 capacidade e horários | Bloqueia escala e programação | Dono |
| P6 área e taxas | Bloqueia segmentação; parte de H1 | Dono |
| P10 processo no WhatsApp | Confirma H1/H2 | Dono |
| Mensuração existente | Define o que medir primeiro | Dono (P9) + leitura do código do site |

## Dependências e conflitos
- Tracking sem especialista ativo (Fase 2): análise preliminar da mensuração pelo orquestrador, `parcial`, `confianca: baixa`.
- Margem e custo por pedido máximo: financial-specialist (Fase 3) não existe; só fórmula.

## Aprovações necessárias
- Nenhuma ação externa nesta entrega.

## Artefatos

### Planilha de contagem de 7 dias (proposta, agregada, sem dados pessoais)
| Data | Turno | Pedidos iFood | Pedidos WhatsApp (direto) | Pedidos vindos do site | Conversas iniciadas | Conversas que viraram pedido confirmado | Conversas só perguntando área/horário | Tempo até 1ª resposta (mediana do turno) |
|---|---|---|---|---|---|---|---|---|

### Plano de investigação
| Ordem | Especialista | Pergunta | Dados que precisa |
|---|---|---|---|
| 0 | tracking (sem especialista ativo → orquestrador, parcial) | Como registrar pedido confirmado por canal hoje, sem ferramenta nova? | P9, P10, código do site |
| 1 | marketing-strategist (PED-02) | Que estratégia aumenta pedidos com margem no canal próprio sem perder volume, e que restrições valem para mídia e follow-up? | ENT-01, perfil, nicho |
| 2 | meta-ads-specialist (PED-03) e google-ads-specialist (PED-04) | Planos condicionados, com mensuração antes de verba | ENT-02 |
| 3 | followup-specialist (PED-05) | Cadências no mesmo turno e recompra com consentimento | ENT-02, ENT-04 |
