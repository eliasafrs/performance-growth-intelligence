---
tipo: ENTREGA
id: ENT-entre-irmaos-20261212-03
responde_a: PED-entre-irmaos-20261212-03
depende_de: [ENT-entre-irmaos-20261212-01, ENT-entre-irmaos-20261212-02]
cliente: entre-irmaos
especialista: meta-ads-specialist (Skill meta-ads)
status: parcial
confianca: baixa
nivel_de_acao: recomendar
requer_aprovacao: sim
---

<!-- Registrada pelo growth-orchestrator em 2026-12-12 a partir da resposta do meta-ads-specialist (o especialista não escreve arquivos). Validação do orquestrador ao final. -->

> Sobre o `nivel_de_acao`: a estrutura do Artefato 3 está no formato de alteração preparada (`templates/campaign-brief.md`). Ela é um **rascunho bloqueado pelos portões V1 a V6**. Só pode subir para `preparar_alteracao` quando os campos `PENDENTE` forem preenchidos com dados do dono. Nada é executado em conta.

## Resumo executivo
- **Não dá para veicular Meta Ads com responsabilidade hoje.** O pedido fecha no WhatsApp, ninguém registra o pedido confirmado com a campanha de origem, e não se sabe se existem conta, pixel ou Instagram oficial. Qualquer verba agora otimizaria para conversa ou clique, e isso não é venda.
- **O plano tem duas partes:**
  - (1) Um pré-requisito de mensuração sem verba: registro de caixa com código de anúncio ou UTM em cada pedido confirmado.
  - (2) Uma estrutura mínima condicionada:
    - Campanha A: aquisição para o canal próprio. O destino é o site com carrinho ou o WhatsApp, conforme o que puder ser medido.
    - Campanha B: remarketing e recompra. Só entra depois.
- **Regras da estrutura:** veiculação só por raio dentro da área de entrega e só nas janelas com capacidade ociosa. Como a programação por horário exige orçamento vitalício (documentação oficial), o teste tem verba total e data de término.
- **Quem decide:** sempre o custo por pedido confirmado frente a CPP_max_próprio = M_próprio × f. Eventos da plataforma servem só para o algoritmo aprender, com o risco declarado.
- **Impacto esperado:** pedidos incrementais no canal próprio com margem positiva depois da mídia. O tamanho é `HIPÓTESE` até P3, P4, P5 e V1.

## 1. Contexto
- **Pergunta (PED-03):** que plano de Meta Ads leva pedidos ao canal próprio medindo pedido confirmado, dentro do raio e da capacidade, e o que precisa existir antes de qualquer verba.
- **Objetivo de negócio:** pedidos confirmados e margem no canal próprio (site + WhatsApp), sem queda de P_total. · `HIPÓTESE` · ENT-02 · 2026-12-12 (confirmar na P12).
- **Restrições aplicadas:** R1 a R8, R10 a R13 e R15 a R19 (ENT-02, Artefato 8); portões V1 a V6 e fórmulas do Artefato 6.
- **Restrições operacionais e financeiras:** margem, capacidade, horário, área, conta, pixel e verba autorizada estão todos `PENDENTE`.

## 2. Diagnóstico
Nível de evidência: **hipótese** (não há dado de conta nem de pedidos).

- **Problema 1 (mensuração):** o evento que representa a venda (pedido confirmado pelo caixa, D1) não existe como dado. Um pixel no site mede no máximo o clique em "finalizar no WhatsApp". Um anúncio de clique para o WhatsApp mede conversas. Nenhum dos dois é pedido (R1).
- **Problema 2 (conversões de mensagem):** levar a compra que acontece no WhatsApp de volta à Meta exige a Conversions API for Business Messaging.
  - Ela é voltada a parceiros e integrações via Cloud API ou On-Premises API.
  - Ela suporta eventos como Purchase com `action_source: business_messaging`.
  - A deduplicação fica por conta do anunciante.
  - A documentação não menciona o app WhatsApp Business. · `PÚBLICO` · developers.facebook.com · consultado em 2026-12-12.
  - Para a loja, provavelmente isso significa trocar a ferramenta de atendimento. É decisão de tracking, **sem especialista ativo (Fase 2)**.
- **Problema 3 (horário e capacidade):** a programação de anúncios por horário só funciona com orçamento vitalício. · `PÚBLICO` · Marketing API, "Pacing and scheduling" ("Only use ad scheduling with lifetime budgets") · consultado em 2026-12-12. Para cumprir R5 e R6, o teste precisa de orçamento total com data de término.
- **Problema 4 (funil com fricção):** o site ainda esconde horário, área e o cardápio além dos lanches (H1, H3). Mídia antes de V2 paga pela fricção.
- **Oportunidade:** o carrinho do site já monta o pedido com itens e preço antes de ir ao WhatsApp. Com pixel e um evento "pedido enviado" com valor, esse é o sinal medido **mais próximo** da venda que a loja pode ter sem trocar o atendimento. Ele também é o ponto natural para gravar a UTM na mensagem do pedido.

## 3. Dados utilizados
| Dado | Valor | Origem | Fonte | Período |
|---|---|---|---|---|
| Canais de pedido | iFood, WhatsApp, carrinho do site que finaliza no WhatsApp | PÚBLICO | site; ENT-02 | 2026-12-12 |
| Endereço | Rua Cachoeira Mangaval, 454, Vila Itaim, Zona Leste (CEP a confirmar) | PÚBLICO | site; ENT-02 | 2026-12-12 |
| Faixa de preço dos lanches | 10 itens, R$ 25,90 a R$ 52,90 | PÚBLICO | site; ENT-02 | 2026-12-12 |
| Diferenciais declarados | "Artesanal de verdade", "Feito para compartilhar", "Fé, família e sabor" | PÚBLICO | site; ENT-02 | 2026-12-12 |
| Conta Meta, Business Manager, pixel, Conversions API | PENDENTE | — | `MARKETING.md`, `TRACKING.md` | — |
| Instagram oficial | 2 perfis em circulação | PÚBLICO | site; ENT-02 | 2026-12-12 |
| Margem, ticket, capacidade, horário, área, verba | PENDENTE | — | P3 a P6, D2, V6 | — |
| Objetivos de campanha (valores da API) | OUTCOME_AWARENESS, OUTCOME_TRAFFIC, OUTCOME_ENGAGEMENT, OUTCOME_LEADS, OUTCOME_APP_PROMOTION, OUTCOME_SALES | PÚBLICO | Marketing API, referência Ad Campaign | consultado em 2026-12-12 |
| Otimizações em clique para WhatsApp | Vendas: CONVERSATIONS, OFFSITE_CONVERSIONS, LINK_CLICKS, IMPRESSIONS, REACH · Engajamento: CONVERSATIONS, LINK_CLICKS · Cadastros: CONVERSATIONS | PÚBLICO | Marketing API, "Ads that Click to WhatsApp" | consultado em 2026-12-12 |
| Otimização para compras no WhatsApp | Objetivo "Vendas ou engajamento", configuração manual, local da conversão "Destino das mensagens" > WhatsApp. Aparece só quando a conta cumpre "critérios exigidos", que a página não lista | PÚBLICO | whatsappbusiness.com (pt-br), "down funnel optimizations" | consultado em 2026-12-12 |
| Conversions API for Business Messaging | Purchase/LeadSubmitted e outros; `ctwa_clid`; sem deduplicação pela Meta; Cloud API ou On-Premises | PÚBLICO | developers.facebook.com | consultado em 2026-12-12 |
| Eventos automáticos de WhatsApp | A Meta detecta "lead" ou "compra" por regex e processamento de linguagem natural, com opt-in. Documentado no contexto da Business Platform | PÚBLICO | developers.facebook.com, Automatic Events API | consultado em 2026-12-12 |
| Programação por horário | Só com orçamento vitalício | PÚBLICO | Marketing API, Pacing and scheduling | consultado em 2026-12-12 |
| Raio de localização personalizada | 1 a 80 km | PÚBLICO | Marketing API, Basic Targeting (guias de terceiros citam 1 a 70 km: conferir na interface) | consultado em 2026-12-12 |
| Público Advantage+ | Não expande localização, idade mínima, idioma nem exclusões | PÚBLICO | Marketing API, Advantage+ Audience | consultado em 2026-12-12 |
| Segmentação por religião | Opções sensíveis (incluindo práticas religiosas) removidas pela Meta a partir de 2022-01-19 | PÚBLICO | Meta for Developers blog, 2021-12-08 | consultado em 2026-12-12 |

> A página da Central de Ajuda "Como escolher um objetivo" (facebook.com/business/help/1438417719786914) **não exibiu o conteúdo** ao WebFetch em 2026-12-12. Os nomes em português da interface (Reconhecimento, Tráfego, Engajamento, Cadastros, Promoção do app, Vendas) vêm da Skill e da página do WhatsApp Business. Os valores da API foram confirmados. **Conferir os nomes na interface no momento da montagem.**

## 4. Recomendações
| # | Recomendação | Plano de execução | Recursos | Nível de ação | Requer aprovação? |
|---|---|---|---|---|---|
| 1 | **Nenhuma verba de Meta antes de V1 a V6** | Bloqueio formal. Este plano fica como rascunho | — | recomendar | sim (G3) |
| 2 | **Criar o registro de atribuição no caixa:** cada pedido confirmado leva canal, origem declarada e código de campanha ou anúncio (UTM no pedido do site ou código na mensagem do WhatsApp) | Artefato 1.3. Dá para rodar já, sem anúncio, junto com V1 | Equipe da loja; tracking **sem especialista ativo** | recomendar | sim (dono) |
| 3 | **Pré-montagem da conta (checklist M1 a M10)** | Artefato 1.2. O dono executa ou autoriza; o PGI não executa | Dono (P1, P9); tracking **sem especialista ativo** | recomendar | sim |
| 4 | **Campanha A (aquisição) com destino escolhido pela medição possível:** site com carrinho e evento "pedido enviado" com valor, se o pixel for viável; senão, WhatsApp otimizando conversas, com código por anúncio | Artefato 3 (árvore de decisão) | Dono; tracking | recomendar (rascunho de alteração) | sim |
| 5 | **Campanha B (remarketing e recompra) só depois de A provar CPP ≤ CPP_max_próprio**, e listas só com consentimento (R12) | Artefato 3 | Dono (P11) | recomendar | sim |
| 6 | **Geografia por raio inscrito na área de entrega**, com pino no endereço; nunca "Itaim" como critério | Artefato 4 | Dono (P6) | recomendar | sim |
| 7 | **Orçamento vitalício com programação nas janelas de capacidade ociosa** | Artefatos 4 e 5 | Dono (P5, V6) | recomendar | sim |
| 8 | **Quatro ângulos criativos com prova real**, mais um de recompra | Artefato 6. Copy **sem especialista ativo**: textos só de referência | Fotos reais (dono); produção **sem especialista ativo** | recomendar | sim |
| 9 | **Testes com uma variável por vez e regras de pausa e escala** | Artefatos 7 e 8 | — | recomendar | sim |
| 10 | **Decidir na Fase 2** se a loja migra o atendimento para uma integração com a Conversions API for Business Messaging | Encaminhar ao tracking quando existir | Tracking (Fase 2) | recomendar | sim |

## 5. Justificativas
| # | Por que | Dados que sustentam | Alternativa descartada e motivo |
|---|---|---|---|
| 1 | Sem pedido confirmado atribuído, CPP não existe | `TRACKING.md`; R1, R2 | "Teste pequeno agora": produziria só custo por conversa, que não decide (R16) |
| 2 | Código ou UTM no pedido é a única ligação campanha → pedido sem integração nova | Fluxo público site → WhatsApp | Depender só de "como nos conheceu": é DECLARADO, com viés de memória; fica como apoio (R17) |
| 4 | O evento do carrinho com valor fica a um passo da venda; a conversa fica a dois ou mais | Carrinho público no site | Otimizar por clique no link ou visualização de página: sinal mais distante da compra |
| 4 | A otimização por compra em mensagens existe, mas exige critérios não listados e, para levar a compra confirmada, a CAPI de mensagens via Cloud API | whatsappbusiness.com; developers.facebook.com, 2026-12-12 | Prometer otimização por compra no WhatsApp já: não verificável para o app WhatsApp Business |
| 5 | Público de remarketing local é pequeno e fragmenta o aprendizado | Skill §9 (estrutura simples com baixo volume) | Conjunto de remarketing desde o dia 1: pouco volume e sobreposição com A |
| 6 | Área é a segmentação principal; o homônimo Itaim Bibi gera desperdício | R7, R8; Advantage+ não expande localização (doc. 2026-12-12) | Segmentar por bairro digitado "Itaim": pode resolver para o Itaim Bibi |
| 7 | R5 e R6 exigem horário; a programação exige orçamento vitalício | Marketing API, 2026-12-12 | Orçamento diário sem programação: veicula com a loja fechada ou com a cozinha cheia |

## 6. Hipóteses
Durações e parâmetros são `HIPÓTESE`, a ajustar quando houver volume real.

| Hipótese | Como testar | Métrica | Duração | Critério de sucesso |
|---|---|---|---|---|
| HM1. Meta gera pedidos confirmados incrementais no canal próprio com CPP ≤ CPP_max_próprio | T1 (Artefato 7) | CPP confirmado atribuído (código/UTM) | mín. 7 dias, máx. 28 dias | CPP ≤ CPP_max_próprio com N ≥ N_min e P_total ≥ base |
| HM2. O destino site com carrinho converte em pedido confirmado a um custo menor que o WhatsApp direto | T3 | CPP confirmado por destino; ticket por destino | 2 ciclos de 7 dias por braço | CPP menor sem ticket menor |
| HM3. O ângulo "vizinhança + área/horário/taxa" reduz conversas sem pedido frente ao ângulo "apetite" | T2 | CPP confirmado por anúncio; % de conversas só sobre área ou horário | até N_min por anúncio | CPP menor ou igual com menos conversas sem pedido |
| HM4. Dias de semana com capacidade ociosa entregam CPP menor que o fim de semana | T4 | CPP confirmado por janela | 2 ciclos de 7 dias | Diferença consistente nas duas semanas |
| HM5. O remarketing traz recompra própria incremental | T5, com grupo de controle se a ferramenta permitir | Recompra própria; CPP de recompra | 4 semanas | Recompra acima da base com CPP ≤ CPP_max_próprio |

## 7. Riscos
| Risco | Probabilidade | Impacto | Mitigação |
|---|---|---|---|
| O algoritmo otimizar para conversa ou carrinho e trazer quem não compra | alta (com evento interino) | alto | O evento interino nunca decide verba; CPP confirmado decide; kill rule k × CPP_max |
| A equipe não registrar o código ou a UTM no pedido | média | alto | V1 com taxa de registro ≥ 95% (`HIPÓTESE`) antes de verba; sem registro, pausa |
| Pedidos atribuídos que aconteceriam de qualquer jeito (canibalizar iFood ou orgânico) | média | alto | Freio R4 (P_total); separar cliente novo de recorrente no registro |
| Demanda acima da capacidade (atraso, avaliação ruim) | desconhecida | alto | Programação só em janelas com C_ociosa > 0; gatilho operacional de pausa |
| Veiculação fora da área | baixa com raio inscrito | médio | Pino no endereço, raio ≤ distância ao limite mais próximo da área; checar no registro os pedidos recusados por área |
| Pixel sem base de consentimento de cookies (LGPD) | desconhecida | médio | Banner e aviso de privacidade antes do pixel (lacuna em `TRACKING.md`); tracking **sem especialista ativo** |
| Fase de aprendizado que não termina por pouco volume | alta | médio | Um conjunto só; nada de editar nos primeiros 7 dias; o volume que a Meta indica para sair do aprendizado precisa ser conferido no Help Center (**não consultado nesta rodada**) |
| Criativo com tema de fé virar segmentação ou rejeição por política | baixa | alto | R13; fé só no tom da marca; nenhuma segmentação por crença (a Meta já removeu essas opções) |
| Promessa de preço frente ao iFood | média | médio | Proibido comparar preço até a D4; sem desconto (R10) |
| Bebida alcoólica no criativo | desconhecida | médio | Não mostrar álcool até conferir a política de álcool da Meta (**não consultada nesta rodada**) |

## 8. Indicadores
| Indicador | Tipo | Linha de base e origem | Meta | Prazo |
|---|---|---|---|---|
| Custo por pedido confirmado atribuído = investimento ÷ pedidos confirmados com código/UTM da campanha | negócio (decide) | sem dado (CONFIRMADO + RASTREADO quando existir) | ≤ CPP_max_próprio | por ciclo de 7 dias, depois de V1 a V6 |
| Margem por pedido atribuído = M_próprio − CPP confirmado | negócio | sem dado (P4) | > margem mínima (D2) | idem |
| P_total nos mesmos dias da semana | negócio (freio) | sem dado (V1) | ≥ base | contínuo |
| Pedidos confirmados atribuídos por janela ÷ C_ociosa da janela | operação | sem dado (P5) | ≤ 1 | por janela |
| Ticket dos pedidos atribuídos | negócio | sem dado (P3) | ≥ ticket próprio base | por ciclo |
| Taxa de registro = pedidos com origem preenchida ÷ pedidos do caixa | qualidade de dado | sem dado | ≥ 95% (`HIPÓTESE`) | antes de verba |
| CPP declarado (origem "anúncio Instagram/Facebook") | apoio | DECLARADO | — | por ciclo |
| Custo por conversa iniciada / por "pedido enviado" | apoio (nunca decide) | RASTREADO | — | por ciclo |
| Frequência, CTR (link), CPM | apoio | RASTREADO | — | por ciclo |
| % de conversas vindas do anúncio que viram pedido confirmado | apoio | contagem agregada | ≥ conversão geral base | por ciclo |

## 9. Próxima ação
- **O quê:**
  - (1) O dono responde P1, P5, P6, P8, P9, D1, D2 e V6.
  - (2) A loja liga o registro de atribuição (Artefato 1.3) junto com V1.
  - (3) O orquestrador anexa o checklist M1 a M10 ao pacote do dono.
  - (4) Revisar este plano quando houver respostas: Rodada 1, passando a rascunho de alteração preenchido.
- **Quem:** orquestrador → dono.
- **Depende de:** aceite desta ENT (portão G3).
- **Quando:** próxima rodada.

## Lacunas
| Dado que falta | Impacto | Quem fornece |
|---|---|---|
| P9: existência de conta de anúncios, Business Manager, página do Facebook e acessos de leitura | Bloqueia M1 a M4 e a auditoria | Dono |
| P8: histórico de anúncios e impulsionamentos | Sem auditoria; plano do zero | Dono |
| P1/D3: Instagram oficial | Bloqueia públicos de engajamento e criativos | Dono |
| P6: área de entrega (bairros e limites) | Bloqueia o raio | Dono |
| P5: horário e capacidade por janela (cozinha, entrega e atendimento) | Bloqueia programação e N_teste | Dono |
| P3, P4, D2: ticket, M_próprio, f, margem mínima | Bloqueia CPP_max e a verba | Dono |
| V6: verba máxima de teste autorizada por escrito | Bloqueia qualquer teste | Dono |
| D1: definição de "pedido confirmado" | Regra de contagem | Dono |
| Plataforma do site e viabilidade de pixel com evento e UTM no carrinho | Define o destino da Campanha A | Dono / tracking **sem especialista ativo** |
| Consentimento de cookies no site | Condição para o pixel | Dono / tracking |
| P11: base de clientes com consentimento | Bloqueia público de lista e recompra paga | Dono |
| P7, D5: itens, preços e combos autorizados | Bloqueia criativo de combo e preço no anúncio | Dono |
| Fotos e vídeos reais do produto e avaliações com permissão | Bloqueia os ângulos 1 e 4 | Dono |
| Biblioteca de Anúncios: anúncios ativos dos dois perfis e de concorrentes na área | Auditoria pública não feita | Orquestrador (leitura manual, depois de P1 e P6) |
| Volume mínimo de eventos para sair da fase de aprendizado; política de álcool; recurso de mensagem pré-preenchida em anúncios de WhatsApp | Não consultados nesta rodada; conferir na montagem | Meta-ads (Rodada 1) |

## Dependências e conflitos
- **Tracking: sem especialista ativo (Fase 2).** Dependem dele M5 a M8 (pixel, evento do carrinho, UTM gravada no pedido, consentimento de cookies), o envio de pedidos confirmados de volta à Meta (offline ou CAPI de mensagens) e a decisão app WhatsApp Business × Cloud API. Até lá, a atribuição é manual, por código.
- **Copy: sem especialista ativo (Fase 2).** Os textos do Artefato 6 são **RASCUNHO DE REFERÊNCIA**, não copy final.
- **Produção de criativos (creative-strategy, Fase 2):** sem especialista ativo. A loja precisa fornecer fotos e vídeos reais.
- **E5 (follow-up):** o atendente precisa registrar código e origem no fluxo (ENT-02, Briefing E5 c). A Campanha A com destino WhatsApp depende de resposta rápida dentro do horário.
- **E4 (Google):** usar o mesmo padrão de UTM e o mesmo registro de caixa, para não contar o mesmo pedido duas vezes. Um pedido recebe uma única origem paga, a do código presente.
- **Acréscimo à fórmula da ENT-02 (para o orquestrador validar):** C_ociosa considera também entrega e atendimento, porque a campanha de mensagem ocupa o atendente. C_ociosa_janela = min(cozinha, entregadores, atendimento) livres na janela.
- **Conflito potencial:** a otimização por compra no WhatsApp pode exigir migrar o atendimento para a Cloud API. Isso muda a operação da loja e é decisão do dono, fora do escopo de mídia.

## Aprovações necessárias
- [ ] G3: aceite deste plano como rascunho condicionado.
- [ ] Registro de atribuição no caixa, com código ou UTM (dono).
- [ ] Checklist M1 a M10: criação ou ajuste de conta, pixel e vínculos (o dono executa ou autoriza; o PGI não executa).
- [ ] Destino da Campanha A (site ou WhatsApp), depois da avaliação de tracking.
- [ ] Parâmetros de decisão: N_min, k, duração do teste e incremento máximo de escala (Artefato 5).
- [ ] Verba máxima de teste por escrito (V6) e janelas de veiculação.
- [ ] Criativos (ângulos, fotos, textos finais aprovados pelo dono).
- [ ] Campanha B e qualquer público de lista (só com P11).

## Artefatos

### Artefato 1. Mensuração necessária e evento interino

#### 1.1 Escada de mensuração
| Nível | O que mede | Como | Status | Pode decidir verba? |
|---|---|---|---|---|
| 0 | Nada | — | **Hoje** (`TRACKING.md`) | Não |
| 1 | Pedido confirmado por canal + origem declarada + **código da campanha** | Registro de caixa (1.3) | Proposto; condição de V1 | **Sim.** É a base do CPP confirmado |
| 2 | Evento interino na Meta: "pedido enviado" com valor (site) ou conversa iniciada (WhatsApp) | Pixel no botão de finalizar do carrinho / métrica nativa da Meta | Depende de M5 a M7 | **Não.** Só treina o algoritmo |
| 3 | Pedido confirmado devolvido à Meta (Purchase) | Upload offline ou Conversions API (site); CAPI for Business Messaging com `ctwa_clid` (WhatsApp, via Cloud API ou parceiro) | Fase 2, tracking **sem especialista ativo** | Sim, combinado com o nível 1. Habilita otimizar por compra |

#### 1.2 Checklist de pré-montagem (o dono executa ou autoriza; nada é feito pelo PGI)
| # | Item | Depende de | Situação |
|---|---|---|---|
| M1 | Conta de anúncios e Business Manager em nome da empresa, com o dono como administrador | P9 | PENDENTE |
| M2 | Página do Facebook e **Instagram oficial único** vinculados ao Business Manager | P1, D3 | PENDENTE |
| M3 | Número do WhatsApp do pedido vinculado à página (destino dos anúncios de mensagem) | P9, P10 | PENDENTE |
| M4 | Forma de pagamento da conta e limite de gasto da conta ≤ verba autorizada (V6), como trava extra | V6 | PENDENTE |
| M5 | Pixel / dataset no site, com aviso de privacidade e consentimento de cookies | plataforma do site; tracking **sem especialista ativo** | PENDENTE |
| M6 | Evento "pedido enviado" (evento padrão ou personalizado, nome a definir pelo tracking) disparado ao finalizar o carrinho, com **valor e moeda** do carrinho | M5 | PENDENTE |
| M7 | Os parâmetros UTM da visita entram no texto da mensagem que o carrinho gera no WhatsApp (ex.: "Ref: A1") | M5; site | PENDENTE |
| M8 | Anúncios de WhatsApp com **mensagem pré-preenchida contendo o código do anúncio** (recurso a conferir na interface; não verificado nesta rodada) | M3 | PENDENTE |
| M9 | Padrão de UTM e códigos (1.4) igual para Meta e Google | E4 | Proposto |
| M10 | Registro de caixa (1.3) rodando há 2 semanas com taxa de registro ≥ 95% (`HIPÓTESE`) | V1 | PENDENTE |

#### 1.3 Registro de atribuição no caixa (agregável, sem dados pessoais no relatório)
Acrescentar à planilha de V1 (ENT-01) estas colunas por **pedido confirmado**:

| Data | Hora | Canal (iFood / WhatsApp direto / site) | Código de referência no pedido (ex.: A1, B2; vazio se não houver) | Origem declarada ("como nos conheceu") | Cliente novo? (sim / não / não sabe) | Valor do pedido | Bairro (para checar área) | Status (confirmado conforme a D1 / cancelado) |
|---|---|---|---|---|---|---|---|---|

- Nome e telefone **não entram** nesta planilha. Se a loja guardar contatos, eles ficam em `data/imports/` (R18).
- **Regra de atribuição:**
  - Código presente → RASTREADO (código).
  - Sem código e origem "anúncio" → DECLARADO.
  - A soma dos dois aparece só como ESTIMADO, com a conta explícita (R17).

#### 1.4 Padrão de códigos e UTM (proposto)
- Site: `utm_source=meta&utm_medium=paid_social&utm_campaign=ei-{aq|rmk}-{site|wa}-{aaaamm}&utm_content={código do anúncio}`
- Código do anúncio: letra do ângulo + número da versão (A1 = Apetite v1, V1 = Vizinhança v1, C1 = Compartilhar v1, P1 = Prova v1, R1 = Recompra v1).

#### 1.5 Evento por campanha e risco
| Campanha | Evento de otimização (interino) | Evento que decide | Risco do interino | Quando trocar |
|---|---|---|---|---|
| A-site | "Pedido enviado" com valor (pixel, M6) | Pedido confirmado com UTM (nível 1) | O carrinho enviado não é pago nem entregue; o algoritmo pode trazer quem desiste no WhatsApp. **Médio** | Quando o nível 3 enviar Purchase confirmado com volume suficiente |
| A-wa | Conversas (CONVERSATIONS), objetivo Vendas ou Engajamento, destino WhatsApp | Pedido confirmado com código (nível 1) | Conversa não é pedido; tende a trazer curiosos e perguntas de área. **Alto** | Quando "compra no WhatsApp" aparecer como opção elegível ou a CAPI de mensagens estiver ativa |
| B (remarketing/recompra) | O mesmo de A | Pedido confirmado com código R* e recompra | Público pequeno, frequência alta. **Médio** | — |

**Descartados como evento:** cliques no link, visualização da página de destino, alcance e "eventos automáticos" de compra detectados pela Meta por linguagem natural. Esses eventos automáticos são uma inferência, não confirmação. A documentação os situa na Business Platform, e a disponibilidade para o app WhatsApp Business não foi confirmada. Podem entrar no máximo como apoio.

### Artefato 2. Auditoria possível nesta rodada
- **Não realizada.** Não há exportação (P8), acesso (P9) nem Instagram oficial definido (P1).
- **Pendente, leitura pública:** Biblioteca de Anúncios da Meta (país: Brasil). Buscar os dois perfis do Instagram e a página da loja, e registrar com data se há anúncios ativos, há quanto tempo e com quais ângulos. Depois da P6, buscar concorrentes na área. É leitura manual pelo orquestrador ou pelo dono; não foi feita aqui, para não enviar o nome do cliente a serviços externos sem necessidade.
- **Quando houver exportação de 90 dias** em `data/processed/`: auditar estrutura, evento usado, gasto fora da área ou do horário, frequência, custo por resultado por anúncio e impulsionamentos do Instagram (que costumam otimizar para engajamento).

### Artefato 3. Estrutura condicionada (`campaign-brief`, seção 5)

**Árvore de decisão do destino da Campanha A**
1. M5 a M7 viáveis (pixel com consentimento + evento com valor + UTM na mensagem)? → **A-site**.
2. Não → M3 e M8 viáveis (WhatsApp vinculado + mensagem com código)? → **A-wa**.
3. Nenhum dos dois → **não veicular**; atribuição impossível.

| Plataforma | Campanha | Objetivo (API / interface, conferir na montagem) | Conjunto | Segmentação | Anúncios | Orçamento | Origem do orçamento |
|---|---|---|---|---|---|---|---|
| Meta | EI-AQ-SITE (se o ramo 1) | OUTCOME_SALES / "Vendas"; local da conversão: site; evento: "pedido enviado" | 1 conjunto único | Pino no endereço, raio inscrito na área (Artefato 4); idade mínima 18 (`HIPÓTESE`: autonomia de compra e pagamento; o dono confirma); público Advantage+ ou amplo dentro do raio; **sem interesses sensíveis**; programação nas janelas ociosas | 3 a 4 anúncios: A, V, C (se a D5 aprovar o combo) e P (só com avaliações reais) | **Vitalício**, = Verba_teste (Artefato 5) | Fórmula; valor PENDENTE (V6) |
| Meta | EI-AQ-WA (se o ramo 2) | OUTCOME_SALES ou OUTCOME_ENGAGEMENT / "Vendas" ou "Engajamento"; destino de mensagens: WhatsApp; otimização: conversas (ou compras, se elegível) | 1 conjunto único | Igual acima; programação termina antes do fechamento, deixando tempo para conversa e preparo (folga definida pelo dono) | Os mesmos ângulos, cada um com código na mensagem pré-preenchida | Vitalício, = Verba_teste | Fórmula; PENDENTE |
| Meta | EI-RMK (**só depois de A aprovada no T1**) | O mesmo objetivo e evento de A | 1 conjunto: engajamento do Instagram oficial e da página (janela a definir); visitantes do site (pixel); lista de clientes **só com consentimento** (P11). Excluir pedidos recentes (janela a definir pelo ciclo de recompra, P2) | Mesmo raio e mesma programação | R1 (recompra / canal próprio) + melhor anúncio de A | Vitalício, Verba_rmk ≤ fração de Verba_teste aprovada pelo dono | Fórmula; PENDENTE |

**Seções restantes do campaign-brief (resumo para a Rodada 1)**
- **1. Contexto:** ENT-01, ENT-02, ENT-03. Gargalo priorizado: H1 (fricção), evidência: hipótese.
- **2. Objetivo:** pedidos confirmados no canal próprio. Meta = N_min com CPP ≤ CPP_max_próprio no período de teste · `HIPÓTESE` até V3 a V6.
- **3. Público e região:** Artefato 4. Entrega confirmada: **não** (P6).
- **4. Oferta:** cardápio regular publicado (V2). Nenhuma oferta promocional. Combo só com a D5. Margem: PENDENTE (P4), então **a campanha não pode escalar**.
- **6. Mensuração:** Artefato 1. Janela de atribuição: usar o padrão da conta, registrado no dia da montagem, sempre igual entre períodos. A decisão usa o nível 1 (caixa), que não depende da janela da Meta.
- **7. Capacidade:** C_ociosa por janela, PENDENTE (P5).
- **8. Testes:** Artefato 7. **9. Riscos:** seção 7. **10. Aprovação:** registro `APR-` criado só pelo dono.

### Artefato 4. Segmentação condicionada
| Elemento | Regra | Depende de |
|---|---|---|
| Ponto de origem | Pino no endereço da loja (Rua Cachoeira Mangaval, 454 · `PÚBLICO`), conferido no mapa antes de salvar | CEP confirmado |
| Raio | **Inscrito:** raio ≤ distância do endereço até o ponto mais próximo do limite da área de entrega. Se a área for irregular, usar vários pinos menores, cada um inteiro dentro da área, ou CEPs ou bairros, se a interface oferecer (conferir) | P6 |
| Mínimo técnico | 1 km (Marketing API, consultado em 2026-12-12) | — |
| Proibido | Digitar "Itaim" para buscar local (R8); qualquer área fora da P6; interesses ou comportamentos ligados a religião ou crença (R13); listas de clientes do iFood (R14) | — |
| Quem é alcançado | Escolher na interface a opção que restringe a quem mora ou está na área, e registrar a opção usada (nomes não consultados nesta rodada) | Montagem |
| Público | Amplo ou Advantage+ dentro do raio (a Meta não expande a localização). Sem interesses no início, por causa do pouco volume | — |
| Idade mínima | 18 (`HIPÓTESE`, o dono confirma) | Dono |
| Horário | Programação = janelas com loja aberta **e** C_ociosa > 0, **menos** a folga final (minutos antes de fechar, definida pelo dono). Exige orçamento vitalício | P5 |
| Posicionamentos | Instagram e Facebook, Feed, Stories e Reels. Sem restrição manual no início | — |
| Listas | Só clientes com consentimento registrado e opção de descadastro (R12), no conjunto RMK | P11 |

### Artefato 5. Lógica de orçamento (só fórmulas; nenhum valor)
Todos os símbolos estão sem valor. Quando preenchidos, os resultados são `ESTIMADO`, com a conta explícita.

1. **Teto de custo:** CPP_max_próprio = M_próprio × f
   - M_próprio = ticket_próprio − CMV − taxas de pagamento − entrega − embalagem (ENT-02).
   - f e margem mínima: D2.
2. **Capacidade:**
   - C_ociosa_j = min(cozinha_livre_j, entregas_livres_j, atendimento_livre_j) por janela j (acréscimo a validar).
   - Janelas veiculadas = {j : C_ociosa_j > 0 e loja aberta}.
   - Pedidos atribuídos esperados por janela ≤ C_ociosa_j.
3. **Tamanho mínimo de leitura:** N_min = pedidos confirmados atribuídos para concluir.
   - Proposta: **N_min = 10** (`HIPÓTESE`, o dono aprova).
   - Justificativa do especialista: com N pedidos, cada pedido a mais ou a menos muda o CPP em cerca de 1/N. Com 10, a variação fica perto de 10%, o que já permite comparar com o teto. Menos que isso decide no ruído. *(Ver ressalva do orquestrador na validação.)*
4. **Verba do teste (vitalício):**
   - Verba_teste = min(V_aut ; CPP_max_próprio × N_teste)
   - N_teste = min(N_min × 1,5 ; Σ_j C_ociosa_j no período). O fator 1,5 é `HIPÓTESE`: folga para que o teste não termine sem leitura por variação de entrega.
5. **Viabilidade:**
   - Se V_aut < CPP_max_próprio × N_min → o teste **não chega a uma decisão** no período.
   - Nesse caso: alongar a duração dentro do máximo, ou não veicular. Nunca baixar N_min para "caber".
6. **Kill rule (pausa da campanha):** gasto acumulado ≥ k × CPP_max_próprio com 0 pedidos confirmados atribuídos → pausar e revisar. Proposta: **k = 3** (`HIPÓTESE`, o dono aprova).
7. **Distribuição:** com orçamento vitalício e programação, a Meta distribui entre as janelas. Conferir na primeira semana se a entrega se concentra em janelas sem capacidade. Se isso acontecer, reduzir a programação, não aumentar a verba.
8. **Remarketing (B):** Verba_rmk ≤ fração aprovada pelo dono × Verba_teste, só depois do T1 aprovado.
9. **Escala:** Artefato 8. Incremento máximo por ciclo de 7 dias = s × verba vigente. Proposta: **s = 20%** (`HIPÓTESE`), limitado por Σ C_ociosa e por nova aprovação escrita.

### Artefato 6. Briefings de criativo (nove elementos)
> Copy **sem especialista ativo** (Fase 2). Os textos abaixo são **RASCUNHO DE REFERÊNCIA**, não copy final.
>
> Restrições comuns a todos os criativos:
> - Só fotos e vídeos reais do produto.
> - "Vila Itaim, Zona Leste" sempre junto (R8). Instagram oficial único (R15).
> - Nada de desconto, frete grátis, urgência ou escassez falsas (R10). Nenhuma comparação de preço com o iFood (D4).
> - Nenhum superlativo não comprovável ("o melhor da ZL"). Fé só como tom da marca, nunca como chamada de público (R13).
> - Nada de álcool em cena até conferir a política da Meta.
> - Preço só se a P7 confirmar que está vigente.

**Briefing A: Apetite (produto em close)**
| Campo | Conteúdo |
|---|---|
| Origem / formato | ENT-03, Campanha A · Reels/Stories 9:16 (6 a 15 s) + Feed 4:5 |
| 1. Objetivo | Pedido no canal próprio (clique no carrinho ou mensagem com código A*) |
| 2. Público | Moradores da área de entrega, com fome no horário, que ainda não conhecem ou não lembram da loja (consciência baixa) |
| 3. Dor ou desejo | Vontade de um lanche caprichado agora, sem arriscar um delivery desconhecido |
| 4. Proposta de valor | Hambúrguer artesanal feito na hora, da Vila Itaim, Zona Leste |
| 5. Gancho | 0 a 3 s: close real do lanche sendo montado ou cortado ao meio, sem texto no primeiro segundo |
| 6. Desenvolvimento | 2 a 3 lanches reais do cardápio, com nome; texto curto com área e horário (depois da P5 e P6) |
| 7. Prova | Filmagem real na cozinha da loja (fonte: dono, data da gravação). Nada de banco de imagens |
| 8. CTA | "Pedir agora" → carrinho do site / "Enviar mensagem" com código A1 |
| 9. Hipótese de conversão | O apetite visual é o motor de decisão no delivery; produto real reduz a desconfiança de loja nova |
| Variações | Gancho: montagem × corte ao meio; formato: vídeo × foto 4:5 |
| Referência (RASCUNHO) | "Artesanal de verdade, feito na hora aqui na Vila Itaim, Zona Leste. Peça pelo site ou WhatsApp." |

**Briefing V: Vizinhança + área, horário e taxa (ataca H1)**
| Campo | Conteúdo |
|---|---|
| Origem / formato | ENT-03, Campanha A · Feed 4:5 + Stories 9:16 |
| 1. Objetivo | Pedido sem conversa prévia sobre área ou horário |
| 2. Público | Moradores da área que pedem delivery e decidem em minutos (consciência média) |
| 3. Dor ou desejo | "Será que entrega aqui? Está aberto? Quanto é a taxa?" |
| 4. Proposta de valor | Hamburgueria de família do bairro, com área, horário e taxa claros |
| 5. Gancho | "Entregamos em [bairros da P6]" em destaque nos primeiros 2 s |
| 6. Desenvolvimento | Horário (P5), faixa de taxa (P6), tempo médio realista (P5), lanche real ao fundo |
| 7. Prova | Dados declarados pelo dono e publicados no site (V2); fachada ou equipe real, com permissão de imagem |
| 8. CTA | "Ver cardápio e pedir" (site) / "Enviar mensagem" com código V1 |
| 9. Hipótese de conversão | Responde no anúncio as perguntas que hoje viram conversa sem pedido; deve reduzir o CPP e a % de conversas só sobre área ou horário (HM3) |
| Variações | Gancho: bairros × horário em destaque |
| Referência (RASCUNHO) | "Da Vila Itaim, Zona Leste, para [bairros]. Aberto [dias e horário]. Taxa a partir de [P6]. Cardápio completo no site." |

**Briefing C: Feito para compartilhar (família e grupo)**
| Campo | Conteúdo |
|---|---|
| Origem / formato | ENT-03, Campanha A · Reels 9:16 + carrossel 4:5 |
| 1. Objetivo | Pedido com mais itens (ticket maior) no canal próprio |
| 2. Público | Famílias e grupos na área, sobretudo nas janelas de fim de semana **com capacidade** (`HIPÓTESE`) |
| 3. Dor ou desejo | Resolver o jantar de todo mundo de uma vez |
| 4. Proposta de valor | "Feito para compartilhar" (diferencial declarado no site): lanches + porções + bebidas reais do cardápio |
| 5. Gancho | Mesa com vários lanches e porções sendo abertos |
| 6. Desenvolvimento | Mostra o pedido para 3 a 4 pessoas montado com itens existentes (P7). Combo **só se a D5 aprovar** composição e preço |
| 7. Prova | Itens e preços do cardápio publicado (V2); cena real |
| 8. CTA | "Monte seu pedido no site" / "Enviar mensagem" com código C1 |
| 9. Hipótese de conversão | Eleva itens por pedido e margem por pedido (H6, ENT-02) sem desconto |
| Variações | Carrossel de itens × vídeo da mesa |
| Restrição extra | Sem a D5: nada de "combo" nem preço fechado de conjunto |
| Referência (RASCUNHO) | "Pra dividir com a família: lanches, porções e bebidas da Entre Irmãos, Vila Itaim, Zona Leste." |

**Briefing P: Prova social real** (só com avaliações reais e permissão)
| Campo | Conteúdo |
|---|---|
| Origem / formato | ENT-03, Campanha A · Feed 4:5 + Stories 9:16 |
| 1. Objetivo | Pedido de quem hesita por não conhecer a loja |
| 2. Público | Consciência média: já viu a loja e não pediu |
| 3. Dor ou desejo | Medo de errar no pedido |
| 4. Proposta de valor | Clientes do bairro aprovam |
| 5. Gancho | Trecho literal de uma avaliação real sobre o lanche |
| 6. Desenvolvimento | 2 a 3 avaliações reais (Google ou site), com data e permissão, mais foto do lanche citado |
| 7. Prova | Captura da avaliação com fonte e data. **Nada de avaliação escrita pela loja nem de avaliação de cliente do iFood sem verificar os termos** (R14) |
| 8. CTA | "Pedir agora" / mensagem com código P1 |
| 9. Hipótese de conversão | Prova de terceiros reduz o risco percebido e melhora a conversão do clique em pedido |
| Variações | Avaliação curta × avaliação longa |
| Condição | Só entra depois da rotina de avaliações (E5) gerar avaliações publicáveis |
| Referência (RASCUNHO) | "\"[trecho real]\": [iniciais], [mês/ano], via Google." |

**Briefing R: Recompra no canal próprio** (Campanha B)
| Campo | Conteúdo |
|---|---|
| Origem / formato | ENT-03, Campanha B · Stories 9:16 + Feed 4:5 |
| 1. Objetivo | Segundo pedido pelo canal próprio |
| 2. Público | Quem engajou com o Instagram oficial ou visitou o site; lista com consentimento (P11). Excluir quem pediu na janela recente |
| 3. Dor ou desejo | Repetir o lanche que gostou, do jeito mais simples |
| 4. Proposta de valor | Pedir direto da loja, pelo site ou WhatsApp, com o cardápio completo |
| 5. Gancho | "Bateu vontade de novo?" sobre o lanche mais vendido (P2/P7) |
| 6. Desenvolvimento | Como pedir em 2 passos pelo site; novidade real do cardápio, se houver |
| 7. Prova | Lanche real; avaliação real, se houver |
| 8. CTA | "Pedir de novo" → site ou mensagem com código R1 |
| 9. Hipótese de conversão | Lembrança no momento da fome com canal direto aumenta a recompra própria (HM5) |
| Restrição extra | Nada de "mais barato que no iFood" (D4); nada de cupom; lista só com consentimento |
| Referência (RASCUNHO) | "Bateu vontade de [lanche]? Peça direto com a gente pelo site ou WhatsApp." |

### Artefato 7. Plano de testes (uma variável por vez)
| # | Hipótese | Variável | Métrica que decide | Duração | Critério de sucesso | Pré-condição |
|---|---|---|---|---|---|---|
| T0 | O registro de atribuição funciona | Nenhuma (sem verba) | Taxa de registro com origem e status | 2 semanas (V1) | ≥ 95% (`HIPÓTESE`) | Planilha 1.3 |
| T1 | HM1: Meta gera pedido confirmado com CPP ≤ CPP_max | Existência da campanha (go/no-go) | CPP confirmado atribuído (código/UTM) | mín. 7, máx. 28 dias, ou até N_min | CPP ≤ CPP_max_próprio com N ≥ N_min e P_total ≥ base nos mesmos dias | V1 a V6 |
| T2 | HM3: o ângulo V supera o ângulo A | Ângulo do criativo (mesmo conjunto) | CPP confirmado por código; apoio: % de conversas só sobre área ou horário | até N_min por ângulo, máx. 28 dias | CPP menor ou igual, com menos conversas sem pedido | T1 aprovado ou em curso com volume |
| T3 | HM2: site × WhatsApp | Destino | CPP confirmado e ticket por destino | 2 ciclos de 7 dias por braço, em sequência ou com o experimento A/B do Gerenciador (conferir disponibilidade) | CPP menor sem ticket menor | Os dois ramos mensuráveis (M5 a M8) |
| T4 | HM4: janela de semana × fim de semana | Programação | CPP confirmado por janela | 2 ciclos de 7 dias | Diferença consistente nas 2 semanas | C_ociosa nas duas janelas |
| T5 | HM5: remarketing traz recompra incremental | Existência do conjunto RMK | Recompra própria; CPP de recompra | 4 semanas | Recompra acima da base com CPP ≤ CPP_max | T1 aprovado; P11 para lista |

Cada teste é registrado no histórico do cliente com hipótese, métrica, duração, investimento, critério, resultado e conclusão.

### Artefato 8. Regras de otimização e de pausa
**Leitura**
- Ler por ciclo fechado de 7 dias, comparando os mesmos dias da semana.
- Nenhuma conclusão com menos de 7 dias **ou** menos de N_min pedidos confirmados atribuídos, salvo os gatilhos de pausa abaixo.
- Nenhuma edição de público, orçamento ou evento nos primeiros 7 dias. Cada edição relevante reinicia o aprendizado.
- Ordem de investigação em qualquer queda: (1) registro e atribuição (a loja anotou os códigos?); (2) mudanças na conta; (3) fadiga do criativo; (4) operação (tempo de resposta e de entrega, ruptura de item); (5) sazonalidade e concorrência.

**Pausar a campanha imediatamente** (recomendação ao dono; o PGI não executa)
- Kill rule: gasto ≥ k × CPP_max_próprio com 0 pedidos confirmados atribuídos.
- Cozinha, entrega ou atendimento saturados na janela: pedidos atribuídos > C_ociosa_j, tempo de entrega acima do prometido, ou mediana de primeira resposta acima do limite definido pelo dono.
- Pedidos ou conversas recorrentes de fora da área (bairro fora da P6 no registro), acima do limite definido pelo dono.
- Taxa de registro abaixo de 95% (`HIPÓTESE`) no ciclo: sem dado, sem verba.
- P_total abaixo da base nos mesmos dias (R4).
- Anúncio reprovado ou restrição de política: pausar e revisar, nunca contornar.

**Pausar um anúncio**
- CPP confirmado do anúncio > CPP_max_próprio depois de gastar ≥ k × CPP_max_próprio no anúncio, com outro anúncio do conjunto abaixo do teto.

**Trocar o criativo** (sinais juntos, nunca isolados)
- Frequência subindo, CTR de link caindo e CPP confirmado subindo por 2 ciclos seguidos. Os limiares são definidos na Rodada 1 a partir da linha de base da própria conta, sem benchmark externo.

**Escalar** (todas as condições, mais aprovação escrita nova)
1. CPP confirmado ≤ CPP_max_próprio por 2 ciclos de 7 dias, com N ≥ N_min em cada ciclo.
2. Margem por pedido atribuído ≥ margem mínima (D2).
3. C_ociosa disponível nas janelas veiculadas, com pedidos atribuídos por janela < C_ociosa_j.
4. P_total ≥ base nos mesmos dias.
5. Frequência sob controle (sem os sinais de troca de criativo).
6. Incremento ≤ s (20%, `HIPÓTESE`) por ciclo, ampliando primeiro janelas ociosas e só depois a verba. **Nunca ampliar o raio além da área.**

**Nunca concluir**
- Que a campanha "funciona" por custo por conversa, carrinho enviado, CTR, alcance ou ROAS sem margem.
- Que o anúncio gerou um pedido só porque a Meta reportou uma conversão: vale o registro do caixa.

---
**Fontes oficiais e públicas consultadas (2026-12-12):**
- [Marketing API: referência Ad Campaign (valores de objective)](https://developers.facebook.com/docs/marketing-api/reference/ad-campaign-group)
- [Marketing API: Ads that Click to WhatsApp](https://developers.facebook.com/documentation/ads-commerce/marketing-api/ad-creative/messaging-ads/click-to-whatsapp)
- [Conversions API for Business Messaging](https://developers.facebook.com/documentation/ads-commerce/conversions-api/business-messaging)
- [WhatsApp Automatic Events API](https://developers.facebook.com/documentation/business-messaging/whatsapp/embedded-signup/automatic-events-api)
- [Marketing API: Pacing and scheduling](https://developers.facebook.com/documentation/ads-commerce/marketing-api/bidding/overview/pacing-and-scheduling)
- [Marketing API: Basic Targeting (raio)](https://developers.facebook.com/docs/marketing-api/audiences/reference/basic-targeting)
- [Marketing API: Advantage+ Audience](https://developers.facebook.com/documentation/ads-commerce/marketing-api/audiences/reference/targeting-expansion/advantage-audience)
- [Meta for Developers: Updating Meta's detailed targeting options (2021-12-08)](https://developers.facebook.com/blog/post/2021/12/08/updating-metas-detailed-targeting-options/)
- [WhatsApp Business: otimizações para compras em anúncios de clique para WhatsApp](https://whatsappbusiness.com/pt-br/resources/resource-library/down-funnel-optimizations-whatsapp/)
- [Central de Ajuda: escolher o objetivo](https://www.facebook.com/business/help/1438417719786914) (o conteúdo não carregou; conferir na interface)

---

## Validação do orquestrador (2026-12-12)
| Verificação | Resultado |
|---|---|
| Nove campos do protocolo + referência a PED-03, ENT-01 e ENT-02 | OK |
| Orçamento em reais | Nenhum. Verba só como fórmula (Artefato 5) |
| Números com rótulo | OK. Parâmetros propostos (N_min = 10, k = 3, s = 20%, taxa de registro ≥ 95%, fator 1,5, idade 18) marcados `HIPÓTESE` e sujeitos à aprovação do dono; limites técnicos da Meta como `PÚBLICO` com fonte e data |
| Conversa/clique tratado como pedido | Não. Evento interino nunca decide verba (Artefato 1.5) |
| Mensuração antes de verba | OK (V1–V6, T0, árvore de decisão "não veicular" se não houver atribuição) |
| Área e Itaim Bibi | OK (raio inscrito; proibido "Itaim" como critério) |
| Capacidade antes de escala | OK; reforçada pelo acréscimo C_ociosa = min(cozinha, entrega, atendimento) |
| Consentimento e LGPD | OK (listas só com P11; nada do iFood; consentimento de cookies antes do pixel; sem segmentação por crença) |
| Documentação oficial consultada | OK, com datas. Itens não consultados (saída do aprendizado, política de álcool, mensagem pré-preenchida, nomes da interface) declarados como pendentes |
| **Ressalva 1: justificativa de N_min** | O argumento "cada pedido muda o CPP em ~1/N" mede granularidade, não ruído. Para contagens pequenas, a incerteza relativa é da ordem de 1/√N (≈ 32% com N = 10). N_min = 10 continua aceitável como `HIPÓTESE` de partida, mas a regra de decisão deve tratar CPP próximo do teto como inconclusivo. Revisar na Rodada 1 |
| **Ressalva 2: acréscimo à fórmula da ENT-02** | Aceito: C_ociosa passa a ser o mínimo entre cozinha, entrega e atendimento livres. Vai para o plano consolidado |
| **Ressalva 3: padrão de UTM/código** | Precisa ser único entre Meta e Google (dependência com ENT-04). Unificação no plano consolidado |
