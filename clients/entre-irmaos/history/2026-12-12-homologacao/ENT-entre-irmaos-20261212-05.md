---
tipo: ENTREGA
id: ENT-entre-irmaos-20261212-05
responde_a: PED-entre-irmaos-20261212-05
depende_de: [ENT-entre-irmaos-20261212-02, ENT-entre-irmaos-20261212-03, ENT-entre-irmaos-20261212-04]   # ENT-03 incluída pelo orquestrador (ajuste 15 da AUD-entre-irmaos-20261212-01)
cliente: entre-irmaos
especialista: followup-specialist (Skill intelligent-followup)
status: parcial
confianca: baixa
nivel_de_acao: preparar_alteracao   # só como documento; nenhuma mensagem enviada ou agendada
requer_aprovacao: sim
---

<!-- Registrada pelo growth-orchestrator em 2026-12-12 a partir da resposta do followup-specialist (o especialista não escreve arquivos). Validação do orquestrador ao final. -->

## Resumo executivo
Não há nenhum volume de conversas, nenhum horário, tempo de entrega, forma de pagamento ou base de contatos. Por isso a entrega fixa o **desenho** e deixa os valores como placeholders ({P5}, {P6}, {P7}, {P10}, {P11}).

O desenho:
- **(1) Atendimento que já responde na primeira mensagem** área, taxa, horário, tempo e cardápio. Isso ataca H1 e H2.
- **(2) Retomadas no mesmo turno**, em minutos, com no máximo 1 ou 2 toques por situação. Só valem dentro da conversa que o cliente abriu e do horário de funcionamento.
- **(3) Registro do pedido confirmado** com código e origem declarada, alimentando o registro de caixa da ENT-03 (1.3).
- **(4) Uma mensagem pós-entrega igual para todos os pedidos do canal próprio**, com pedido de avaliação sem incentivo e sem filtro.
- **(5) Recompra e inativos em semanas**, só com consentimento explícito e registrado (P11) e saída com uma palavra.

Confiança `baixa` para o impacto: os intervalos e a prioridade são `HIPÓTESE`. As regras do canal e da LGPD foram verificadas na documentação oficial em 2026-12-12.

Há um conflito registrado e resolvido: o nicho manda "pedir avaliação se positivo", o que viola a política 7400114 do Google. Pedir só a quem gostou é seletividade, e a política proíbe.

## 1. Contexto
- **Pergunta (PED-05):** quais cadências de WhatsApp recuperam pedidos no mesmo turno e aumentam a recompra, respeitando o consentimento, e como o pós-venda gera avaliações reais no Google.
- **Objetivo de negócio:** pedidos confirmados no canal próprio e recompra própria · `HIPÓTESE` até a P12 · ENT-02.
- **Restrições aplicadas:** R1, R5, R10, R12, R14, R18 e R19 (Briefing E5, ENT-02, Artefato 9). Política 7400114 e item 18 da ENT-04. Registro de caixa da ENT-03 (1.3). Código do pedido conforme o Artefato 7 da ENT-04.
- **Compra de impulso:** a decisão leva minutos (`niches/hamburgueria/followup.md`). Retomadas de pedido em minutos; recompra em semanas.
- **Situação:** rodada 0. Estão `PENDENTE`: ferramenta do WhatsApp, quem atende, horário, tempos de preparo e entrega, pagamento, base e consentimento, ofertas autorizadas e mais vendidos (`SALES.md`, `BUSINESS.md`).

## 2. Diagnóstico
Nível de evidência: **hipótese** (nenhuma conversa foi observada).

- **Problema 1, fricção na entrada (H1):** horário, área e taxa não estão publicados · `PÚBLICO` · site · 2026-12-12. Quase toda conversa deve começar com essas perguntas, e cada pergunta é um ponto de abandono.
- **Problema 2, conversas sem retomada (H2, ENT-01):** não existe processo de follow-up (`SALES.md`). Num pedido de impulso, quem some por 20 minutos tende a pedir em outro lugar · `HIPÓTESE`.
- **Problema 3, o pedido não vira dado:** sem código e sem origem registrada, não dá para medir a conversão nem a recuperação (R1, R17).
- **Problema 4, prova social:** o site mostra avaliações "em breve" · `PÚBLICO`. O Business Profile não foi verificado (ENT-04).
- **Problema 5, recompra sem base legal conhecida:** não se sabe se há contatos guardados nem se houve consentimento (P11). Até lá, nenhuma mensagem promocional.
- **Oportunidade:** as maiores alavancas não custam verba. São resposta pronta na primeira mensagem, um único toque útil no mesmo turno, registro do pedido, pós-entrega para todos e um pedido de consentimento feito no momento certo.

## 3. Dados utilizados
| Dado | Valor | Origem | Fonte | Período / consulta |
|---|---|---|---|---|
| Canais de pedido | iFood, WhatsApp e carrinho do site que termina no WhatsApp | PÚBLICO | site; `SALES.md` | 2026-12-12 |
| Processo | "Disponibilidade, entrega e condições finais são confirmadas pela equipe" | PÚBLICO | site (cardápio) | 2026-12-12 |
| Cardápio | 10 hambúrgueres, R$ 25,90 a R$ 52,90; combos, porções, bebidas, sobremesas e adicionais sem itens | PÚBLICO | `BUSINESS.md` | 2026-12-12 |
| Horário, área, taxa, tempo, pagamento | Não publicados | PENDENTE (P5, P6, P10) | site | 2026-12-12 |
| Ferramenta do WhatsApp, quem atende, base, consentimento | Desconhecidos | PENDENTE (P10, P11) | `SALES.md` | — |
| Volumes por situação | Nenhum | PENDENTE | — | — |
| **Escopo da política do WhatsApp** | A Política de Mensagens rege o app WhatsApp Business e a WhatsApp Business Platform. Última atualização: 23/09/2026 | PÚBLICO | [whatsappbusiness.com/pt-br/policy](https://whatsappbusiness.com/pt-br/policy/) | consulta 2026-12-12 |
| **Opt-in** | Só contatar quem forneceu o número **e** deu permissão. A empresa escolhe o método de adesão | PÚBLICO | idem | consulta 2026-12-12 |
| **Pedidos de parar** | "Você deve respeitar todas as solicitações" de bloqueio ou de parar, dentro ou fora do WhatsApp | PÚBLICO | idem | consulta 2026-12-12 |
| **Janela de atendimento** | 24 h, reiniciada a cada nova mensagem do usuário. Fora dela, só modelos de mensagem aprovados. Automação permitida, com caminho claro para um humano | PÚBLICO | idem; [Pricing, Meta for Developers](https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing) | consulta 2026-12-12 |
| **Conteúdo do opt-in** | Dizer com clareza que a pessoa está aceitando receber comunicação **e o nome da empresa**. Pode ser genérico (não específico do WhatsApp), desde que cumpra a lei local. Recomenda opt-ins por categoria e instruções claras de saída | PÚBLICO | [Getting opt-in, Meta for Developers](https://developers.facebook.com/docs/whatsapp/overview/getting-opt-in) (sem data na página; cita a atualização da política de nov/2024) | consulta 2026-12-12 |
| **Categorias de modelo (Platform)** | *Utility*: sem intenção promocional e específico do usuário ou essencial (confirmação, entrega), sem upsell nem oferta. Pesquisa de satisfação só é utility se citar a transação específica; pedido genérico não é aprovado como utility; com conteúdo promocional vira *marketing*. Conteúdo misto ou vago = *marketing* | PÚBLICO | [Template categorization, Meta for Developers](https://developers.facebook.com/documentation/business-messaging/whatsapp/templates/template-categorization) | consulta 2026-12-12 |
| **Preços (Platform)** | Desde 01/10/2026: mensagens de serviço cobradas a partir da 1.001ª do mês por número (franquia de 1.000). Utility na janela voltou a ser cobrada. Marketing cobrado por mensagem entregue | PÚBLICO | [Pricing, Meta for Developers](https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing) | consulta 2026-12-12 |
| **Recursos do app WhatsApp Business** | Perfil comercial com horário, saudação para quem inicia conversa, catálogo, respostas rápidas, mensagem de ausência fora do horário, etiquetas, listas de transmissão (para "usuários qualificados em países selecionados"), links curtos e QR codes. A página não traz preços | PÚBLICO | [Recursos do app, WhatsApp Business](https://whatsappbusiness.com/pt-br/products/business-app-features/) | consulta 2026-12-12 |
| Política de avaliações do Google | Proibido incentivo, pedido seletivo, desencorajar avaliação negativa, conflito de interesses e avaliação falsa | PÚBLICO | Política 7400114 (citada na ENT-04) | consulta 2026-12-12 (ENT-04) |
| LGPD | Consentimento como base legal (art. 7º, I) e sua forma (art. 8º); revogação gratuita e facilitada (art. 8º, §5º); direitos do titular, incluindo oposição (art. 18) | PÚBLICO | [Lei 13.709/2018](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm), referência da Skill (§14), verificada em 2026-12-12; não reconsultada nesta entrega | — |

## 4. Recomendações
| # | Recomendação | Plano de execução | Recursos | Nível de ação | Requer aprovação? |
|---|---|---|---|---|---|
| 1 | **Usar pelo menos o app WhatsApp Business** no número do site, com perfil comercial (horário), saudação, mensagem de ausência, respostas rápidas e etiquetas | Artefato 1. Decisão D-F1 | Dono (P10) | recomendar | sim |
| 2 | **Respostas prontas e primeira resposta completa** (área, taxa, horário, tempo, pagamento, cardápio) | Artefato 3. Preencher com P5, P6, P7 e P10; cadastrar como respostas rápidas | Dono; copy **sem especialista ativo** | preparar_alteracao | sim |
| 3 | **Fluxo de atendimento com confirmação, origem declarada e registro do código no caixa** | Artefato 3 (passos 4 a 7) + registro da ENT-03 (1.3) | Equipe; tracking **sem especialista ativo** | preparar_alteracao | sim |
| 4 | **Retomadas no mesmo turno, situações S1 a S4 e S6** | Artefato 4. Máximo de 1 toque (S4: 2), só no horário e só se a cozinha consegue cumprir o tempo informado | Quem atende | preparar_alteracao | sim |
| 5 | **Pós-entrega único e igual para todos os pedidos do canal próprio**, com link de avaliação sem incentivo e sem filtro | Artefato 4 (S7). Link só depois de o Perfil estar verificado (ENT-04, item 2) | Equipe | preparar_alteracao | sim |
| 6 | **Pedido de consentimento explícito e registrado**, separado do pedido | Artefato 5 | Equipe; dono define a frequência máxima | preparar_alteracao | sim |
| 7 | **Recompra e inativos em semanas, só com consentimento** | Artefato 4 (S9, S10). Só a estrutura: texto final depois de P11 e D5 | Dono | recomendar | sim |
| 8 | **Clientes do iFood fora de qualquer cadência** (R14) | Nada de usar contatos ou dados obtidos pelo iFood. Pós-venda só no canal próprio até verificar os termos | — | recomendar | sim |
| 9 | **Planilha de turno com contagens agregadas** | Artefato 7 | Equipe | preparar_alteracao | sim |
| 10 | **Corrigir `niches/hamburgueria/followup.md` e a Skill `intelligent-followup` §9** para remover "avaliação só se positivo" | Ver Dependências e conflitos, item 1 | Responsável pelo PGI | recomendar | sim |

## 5. Justificativas
| # | Por que | Dados que sustentam | Alternativa descartada e motivo |
|---|---|---|---|
| 1 | Os recursos que o fluxo usa (ausência, respostas rápidas, etiquetas, horário no perfil) constam da página oficial do app Business. A Platform tem custo por mensagem desde 01/10/2026 e exige modelos aprovados | Fontes da seção 3 | Começar pela Platform: custo e integração antes de saber o volume. Fica para quando houver volume e base com consentimento |
| 2 | Cada dúvida respondida antes de ser feita tira um passo do funil (H1) | `sales-funnel.md`; ENT-02 H1 | Só "responder mais rápido": ajuda, mas não tira o passo |
| 3 | Sem código e origem, nenhuma recuperação ou campanha pode ser medida (R1, R17) | ENT-03 1.3; ENT-04 Artefato 7 | Medir só conversas: viola "lead não é venda" |
| 4 | Num pedido de impulso, a retomada só vale no mesmo turno. Um toque útil vence vários genéricos | `followup.md`; Skill §9 | Cadência D0/D1/D2: no dia seguinte, a fome passou. Vira spam |
| 5 | Pedir a todos, na mesma mensagem e sem condição, é a única forma compatível com a 7400114 | ENT-04 seção 3 | "Gostou? Então avalie" (review gating): proibido; risco de remoção de avaliações |
| 6 | A Meta exige opt-in com o nome da empresa. A LGPD exige consentimento demonstrável e revogação facilitada | Seção 3 | Opt-in implícito ("quem pediu aceitou"): não é demonstrável e conflita com R12 |
| 7 | Recompra é mensagem iniciada pela empresa, fora da janela: exige permissão (política) e base legal (LGPD) | Seção 3; R12 | Lista de transmissão para todos os contatos do celular: viola a política e a LGPD |
| 8 | Dados de cliente do iFood vêm de outra relação contratual; os termos não foram verificados | ENT-02 (R14) | Usar o telefone que aparece no pedido do iFood: risco contratual e de LGPD |

## 6. Hipóteses
Todas as durações e intervalos são `HIPÓTESE`.

| Hipótese | Como testar | Métrica | Duração | Critério de sucesso |
|---|---|---|---|---|
| HF1 (= H2). Uma retomada no mesmo turno (S1 a S3) aumenta a conversão | Semana base só com contagem, sem toques; depois, toques nos mesmos dias da semana. Alternativa: alternar dias com e sem toque | Conversão conversa → pedido confirmado; recuperação por situação | 1 semana base + 2 semanas | Conversão acima da base, sem aumento de pedidos de parar ou de reclamações |
| HF2. A primeira resposta completa reduz o abandono | Antes e depois de ativar a saudação e as respostas prontas | % de conversas só sobre área ou horário; conversão; mediana do tempo até a 1ª resposta | 1 + 2 semanas (junto com H1 da ENT-02) | Conversão sobe e a mediana cai |
| HF3. O pós-entrega para todos aumenta as avaliações reais no Perfil | Contar avaliações novas antes e depois de ativar o link | Avaliações novas por semana ÷ pedidos próprios entregues | 4 semanas depois do Perfil verificado | Mais avaliações, todas de clientes reais |
| HF4. Pedir consentimento logo após a confirmação forma uma base própria sem atrito | Contar perguntas e respostas SIM | Taxa de consentimento | 4 semanas | Base crescendo e nenhuma queixa |
| HF5. A mensagem para a base com consentimento aumenta a recompra própria | Depois de P11 e D5; comparar a recompra de quem tem consentimento antes e depois dos envios | Recompra no canal próprio; opt-out | 6 a 8 semanas | Recompra acima da base, opt-out dentro do limite combinado com o dono |
| HF6. Os intervalos propostos (Artefato 4) são os melhores | Variar só um intervalo de cada vez, depois de HF1 | Recuperação por situação | Depois de HF1 | Variante com recuperação maior e o mesmo opt-out |

## 7. Riscos
| Risco | Probabilidade | Impacto | Mitigação |
|---|---|---|---|
| Mensagem percebida como insistência (bloqueio ou denúncia do número) | média | alto | No máximo 1 toque (S4: 2), sempre com algo útil, encerramento definido e consulta ao histórico antes de cada toque |
| Avaliação pedida de forma seletiva ou com incentivo | média (o nicho induz ao erro) | alto (remoção, penalidade) | Mensagem S7 única para todos; frases proibidas listadas; conflito corrigido no nicho e na Skill |
| Consentimento inválido (implícito, pré-marcado, condição para pedir) | média | alto (LGPD) | Pergunta separada e opcional, resposta SIM registrada com a versão do texto (Artefato 5) |
| Uso de contatos do iFood | média | alto | R14; contatos do iFood fora de todas as cadências |
| Prometer tempo de entrega irreal para fechar o pedido | média | alto (avaliação ruim) | O tempo informado é sempre o que a cozinha diz no momento; proibido arredondar para baixo |
| Retomadas no pico com a cozinha cheia | média | alto | Suspender S1 a S3 quando a cozinha não cumpre o tempo informado (capacidade antes de escala) |
| Dados pessoais em planilhas e relatórios | média | alto | Planilha de turno só com contagens; contatos e consentimentos só em `data/imports/` (R18) |
| A equipe não segue o fluxo no pico | alta | médio | Respostas rápidas cadastradas; etiquetas; checklist de 1 página por turno |
| Custo inesperado se migrar para a Platform | baixa agora | médio | Decidir só com volume conhecido; preços conferidos na data da decisão |

## 8. Indicadores
| Indicador | Tipo | Linha de base e origem | Meta | Prazo |
|---|---|---|---|---|
| Conversão conversa → pedido confirmado = pedidos confirmados vindos de conversa ÷ conversas iniciadas | negócio (decide) | sem dado; CONFIRMADO (caixa) ÷ contagem | acima da base | 2 semanas depois da ativação · HIPÓTESE |
| Recompra no canal próprio = clientes próprios com 2+ pedidos confirmados ÷ clientes próprios no período | negócio (decide) | sem dado; exige código de cliente (P11) | acima da base | 8 semanas · HIPÓTESE |
| Recuperação por situação (S1 a S4) = pedidos confirmados após toque ÷ conversas que receberam toque | apoio | sem dado | acima de zero e estável | contínuo |
| Opt-out = pedidos de parar ÷ contatos que receberam mensagem promocional | apoio (freio) | sem dado | ≤ limite que o dono definir · HIPÓTESE | contínuo |
| Mediana do tempo até a 1ª resposta (amostra por turno) | apoio | sem dado (H2) | abaixo da base | 2 semanas |
| Taxa de consentimento = SIM ÷ pedidos de consentimento feitos | apoio | sem dado | — | 4 semanas |
| Avaliações novas no Perfil ÷ pedidos próprios entregues | apoio | não verificado | crescer só com clientes reais | 4 semanas depois da verificação |

## 9. Próxima ação
- **O quê:** o orquestrador inclui no envio ao dono as decisões D-F1 a D-F7 e as perguntas complementares do bloco Lacunas (formas de pagamento, quem atende, quem confirma o pagamento). O responsável pelo PGI decide a correção do nicho e da Skill (conflito 1).
- **Quem:** orquestrador, dono e responsável pelo PGI.
- **Depende de:** aceite desta ENT (portão G4) e respostas de P5, P6, P7, P10, P11 e D1.
- **Quando:** nesta rodada. A semana base (HF1, HF2) começa junto com V1.

## Lacunas
| Dado que falta | Impacto na recomendação | Quem pode fornecer |
|---|---|---|
| P10: ferramenta do WhatsApp (app comum, Business, Platform), quem atende, quantas pessoas por turno | Define as regras do canal e os recursos (D-F1) | Dono |
| P10: formas de pagamento; pagamento antes ou na entrega; quem confirma | Define se S4 existe e o texto de `/pag` | Dono |
| P5: dias, horários, último pedido, faixa de tempo por janela, pico com cozinha cheia | Horário das cadências (R5); texto de `/horario` e `/tempo`; suspensão no pico | Dono |
| P6: bairros e taxa por faixa | `/area`, `/taxa`, `/fora` | Dono |
| P7: itens e preços existentes; D5: combos | Sugestões no atendimento e conteúdo de recompra | Dono |
| P11: contatos guardados? consentimento já obtido? de que forma? | **Bloqueia S9 e S10**; define se a base atual pode ser usada (só se o consentimento for demonstrável) | Dono |
| D1: "pedido confirmado" = pago ou entregue | Momento exato do registro no caixa | Dono |
| D3: grafia do nome | Nome da empresa no texto de consentimento (exigência da Meta) | Dono |
| Business Profile verificado e link de avaliação | Link em S7 | Dono (ENT-04, itens 1 e 2) |
| Termos atuais do iFood | Se o pós-venda e o cartão podem chegar a pedidos do iFood | Orquestrador / dono |
| Padrão único de código do pedido (ENT-04, ressalva 4) | Formato de {CÓDIGO} | Plano consolidado; tracking (Fase 2) |
| Volume de conversas por situação | Prioridade real (hoje por hipótese) | Planilha de turno (Artefato 7) |

## Dependências e conflitos
1. **Conflito resolvido: avaliação "se positivo" × política 7400114.**
   - O que diz o nicho: `niches/hamburgueria/followup.md`, situação 5, manda "pedir avaliação se positivo".
   - O que diz a Skill: `intelligent-followup` §9 diz "pedido de avaliação só depois de experiência positiva confirmada pela própria pessoa".
   - Por que conflita: as duas instruções condicionam o pedido à satisfação. É pedido seletivo (review gating), proibido pela política de contribuição 7400114 (ENT-04, seção 3).
   - **Resolução nesta entrega:** vale a política. O pedido vai a **todos** os pedidos entregues do canal próprio, na mesma mensagem, sem pergunta prévia de satisfação, sem incentivo e sem texto que desencoraje avaliação negativa.
   - As únicas exclusões usam critérios objetivos, não ligados à satisfação: pedido cancelado ou não entregue, pessoa que pediu para parar, mensagem que cairia fora da janela ou do horário.
   - **Pendência:** corrigir o nicho e a Skill §9. São conhecimentos genéricos, sem identificar o cliente. A correção exige aprovação do responsável e registro no `CHANGELOG.md`. Este especialista não escreve arquivos.
2. **Termos do iFood (ENT-02):** S7 e o pedido de consentimento valem só para pedidos do canal próprio até a verificação dos termos. Nenhum dado do iFood entra em cadência (R14).
3. **Tracking, sem especialista ativo (Fase 2):** o formato do {CÓDIGO} e o padrão único (ENT-04, ressalva 4) ficam com o consolidado e o tracking. O fluxo aqui funciona com o código que chegar na mensagem pré-preenchida, ou sem código (origem só declarada).
4. **Copy, sem especialista ativo (Fase 2):** todas as mensagens são referência para aprovação do dono, `parcial`.
5. **E3 (Meta):** o código de anúncio "R1 = Recompra" (ENT-03, 1.4) e as mensagens para a base precisam de um código próprio no link ({CÓDIGO-BASE}) para não misturar mídia paga e base com consentimento.
6. **E4 (Google):** a pergunta de origem separa "Google: anúncio" de "Google: Maps/busca" e inclui "Google: não sei". O código é a fonte principal; a resposta declarada só confere (ENT-04).
7. **Capacidade (ENT-02, R6):** retomadas e mensagens para a base nunca rodam com a cozinha sem capacidade ociosa.

## Aprovações necessárias
- [ ] D-F1. Ferramenta: app WhatsApp Business no número do site (recomendado nesta fase) ou Platform.
- [ ] D-F2. Textos das respostas prontas e da primeira resposta (Artefato 3), depois de preencher P5, P6, P7 e P10.
- [ ] D-F3. Pergunta "como nos conheceu" e registro do código no caixa (Artefato 3, passos 5 e 7).
- [ ] D-F4. Texto do consentimento, frequência máxima prometida e forma de registro (Artefato 5).
- [ ] D-F5. Mensagem pós-entrega S7 com link de avaliação, para todos os pedidos do canal próprio.
- [ ] D-F6. Cadências S1 a S4 e S6, com os intervalos `HIPÓTESE`.
- [ ] D-F7. Estrutura de recompra e inativos (S9, S10). Texto final só depois de P11 e D5.
- [ ] Correção do nicho e da Skill §9 (responsável pelo PGI).

Nenhuma mensagem é enviada ou agendada pelo PGI. Quem envia é a equipe da loja, depois da aprovação por escrito do dono.

---

## Artefatos

### Artefato 1. Regras do canal WhatsApp (verificadas em 2026-12-12)
| Regra | O que vale | Consequência no plano |
|---|---|---|
| Escopo | A política rege o app Business e a Platform (atualizada em 23/09/2026) | Vale qualquer que seja a ferramenta do Business |
| Janela de atendimento | 24 h desde a última mensagem do cliente, reiniciada a cada nova mensagem. Fora dela, só modelo aprovado | S1 a S4, S6 e S7 acontecem **dentro** da janela. Nada iniciado pela loja depois de 24 h sem consentimento |
| Opt-in | Número fornecido + permissão, com o nome da empresa e o que a pessoa vai receber | Artefato 5 |
| Parar | Respeitar todo pedido de parar ou bloqueio, dentro ou fora do WhatsApp | Artefato 6 |
| Automação | Permitida na janela, com caminho para um humano | Saudação e ausência automáticas; o resto, humano |
| Categorias (Platform) | Utility: específica, sem promoção nem upsell. Pesquisa só se citar o pedido. Mistura = marketing | Se migrar para a Platform: S7 fora da janela exigiria modelo utility citando o pedido; S9 e S10 = modelos marketing com saída |
| Preços (Platform) | Desde 01/10/2026, serviço cobrado após 1.000 mensagens por mês por número; utility na janela cobrada; marketing por mensagem | Entra na decisão D-F1, com valores conferidos no dia |
| App comum (não Business) | A página consultada não trata do app comum; os recursos de empresa citados são do app Business | Recomendação mínima: app Business (D-F1) |

**Regra mais restritiva até a D-F1:** só mensagens de atendimento dentro de 24 h da última mensagem do cliente, dentro do horário (R5). Nenhuma mensagem promocional.

### Artefato 2. Mapa de situações priorizado
Prioridade = receita potencial × probabilidade de recuperação × facilidade · `HIPÓTESE` (não há volumes).

| Prio. | # | Situação | Base legal | Volume e origem | Cadência |
|---|---|---|---|---|---|
| 0 | S0 | Primeira resposta e atendimento | Atendimento (o cliente iniciou) | PENDENTE (planilha de turno) | Fluxo do Artefato 3 |
| 1 | S4 | Pedido fechado, pagamento não concluído (se houver pagamento antecipado, P10) | Atendimento, na janela | PENDENTE | 2 toques, minutos |
| 2 | S3 | Iniciou o pedido (carrinho chegou, itens escolhidos) e não confirmou | Atendimento, na janela | PENDENTE | 1 toque, minutos |
| 3 | S2 | Perguntou (área, taxa, tempo, produto), recebeu resposta e sumiu | Atendimento, na janela | PENDENTE | 1 toque, minutos |
| 4 | S1 | Pediu cardápio e não pediu | Atendimento, na janela | PENDENTE | 1 toque, minutos |
| 5 | S6 | Mandou mensagem com a loja fechada | Atendimento (resposta a quem perguntou), só se < 24 h | PENDENTE | Ausência automática + 1 resposta na abertura |
| 6 | S7 | Pedido do canal próprio entregue | Atendimento ligado ao pedido, na janela | PENDENTE | 1 mensagem, igual para todos |
| 7 | S8 | Pedido de consentimento | Coleta do consentimento (art. 7º, I e art. 8º) | — | 1 pergunta, opcional |
| 8 | S9 | Cliente recorrente do canal próprio | **Promocional: exige consentimento registrado (P11)** | PENDENTE | Semanas |
| 9 | S10 | Inativo do canal próprio | **Promocional: exige consentimento registrado (P11)** | PENDENTE | 2 toques, semanas |
| — | S11 | Clientes e contatos do iFood | **Sem base para marketing próprio (R14)** | — | **Fora** |
| — | S12 | Fora da área ou pediu para parar | — | — | Resposta de encerramento; sem cadência |

### Artefato 3. Fluxo de atendimento (S0), com respostas prontas
**Passo 1. Primeira resposta.** Cadastrar como saudação, se for usar o app Business, ou como resposta rápida `/oi`:
> Oi, aqui é da {NOME-D3}! Nosso cardápio com preços: {LINK-CARDÁPIO}. Entregamos em {P6-bairros} e a taxa é {P6-taxa por faixa}. Hoje estamos abertos até {P5-último pedido}. O que vai ser hoje?

Até o cardápio do site ficar completo (V2), enviar a lista ou foto dos itens da P7 no lugar do link.

**Passo 2. Respostas prontas (respostas rápidas).** Duas variações cada; preencher antes de usar.

| Atalho | Variação A | Variação B |
|---|---|---|
| `/area` | Entregamos nestes bairros: {P6-bairros}. Me passa seu bairro que eu confirmo. | Atendemos {P6-bairros}. Qual o seu bairro? Já te digo se chega aí. |
| `/taxa` | A taxa depende do bairro: {P6-taxa por faixa}. Qual é o seu? | Para {bairro informado}, a taxa é {P6}. O total com a entrega eu te passo no resumo do pedido. |
| `/horario` | Funcionamos {P5-dias e horários}. O último pedido é às {P5-último pedido}. | Estamos abertos {P5-dias} das {P5-abertura} às {P5-fechamento}. |
| `/tempo` | Agora o tempo está em torno de {P5-faixa do momento, dita pela cozinha}. | Neste momento a entrega está levando {P5-faixa do momento}. Se mudar, eu te aviso. |
| `/pag` | Aceitamos {P10-formas}. {P10-pagamento antes ou na entrega}. | Pode pagar com {P10-formas}. Quer que eu já te mande os dados? |
| `/cardapio` | Cardápio completo com preços: {LINK-CARDÁPIO}. Pode montar por lá que o pedido chega aqui pronto, ou me diz o que vai querer. | Te mando o cardápio: {LINK-CARDÁPIO}. Se quiser ajuda para escolher, me fala quantas pessoas vão comer. |
| `/fora` | Poxa, no seu bairro a gente ainda não entrega. Hoje atendemos {P6-bairros}. Obrigado por chamar! | Infelizmente {bairro} ainda não está na nossa área ({P6-bairros}). Obrigado pelo contato! |

**Regras das respostas:**
- `/tempo`: sempre a faixa real do momento. Nunca prometer um tempo menor para fechar o pedido.
- `/fora`: encerra a conversa, sem retomada.
- `/cardapio`: sugestão de itens só com os da P7. Combo só depois da D5. Nenhum desconto (R10).

**Passo 3. Montagem.** Adicional ou bebida só se existirem na P7, oferecidos uma vez, sem insistir.

**Passo 4. Resumo e confirmação:**
> Confirmando seu pedido: {itens} · total {valor dos itens + taxa} · entrega em {endereço} · pagamento: {forma}. O tempo agora está em {P5-faixa do momento}. Posso confirmar?

**Passo 5. "Como nos conheceu".** Logo depois do "sim". Nunca bloqueia o pedido; se a pessoa não responder, registrar "não respondeu".
> Pergunta rápida, pra gente saber o que funciona: como você conheceu a gente? Responde só com o número:
> 1 Google: anúncio (patrocinado) · 2 Google: Maps ou busca normal · 3 Google: não sei se era anúncio · 4 Instagram: anúncio (patrocinado) · 5 Instagram: perfil, post ou stories · 6 Cartão ou QR na embalagem · 7 Indicação de alguém · 8 Já pedi pelo iFood · 9 Já sou cliente daqui · 10 Outro

- Se a mensagem chegou com código pré-preenchido (carrinho do site, anúncio), **mantenha a pergunta**. O código é a fonte principal (RASTREADO); a resposta é DECLARADO e só confere (R17).

**Passo 6. Pagamento** conforme a P10. Se ficar pendente, entra em S4.

**Passo 7. Registro no caixa, no momento da confirmação definido pela D1.**
- **Se D1 = pago:** registrar quando o pagamento for confirmado.
- **Se D1 = entregue:** registrar quando a entrega for confirmada.
- **Colunas (ENT-03, 1.3):** data, hora, canal, {CÓDIGO} (vazio se não houver), origem declarada (número do passo 5), cliente novo (sim, não, não sabe), valor, bairro, status.
- **Sem nome e sem telefone.**
- **Etiqueta no app:** "Pedido confirmado".

**Passo 8. Consentimento** (Artefato 5), depois da confirmação.

**Passo 9. Pós-entrega** (S7).

### Artefato 4. Cadências (formato `templates/lead-followup.md`)
**Regras comuns a todas:**
- Antes de cada toque, ler a conversa inteira.
- Nenhum toque se o cliente já pediu, disse "não" ou pediu para parar.
- Só dentro do horário (R5) e dentro de 24 h da última mensagem do cliente.
- Nenhuma variação é repetida na mesma conversa.
- S1 a S3 ficam suspensas quando a cozinha não consegue cumprir o tempo informado.
- **Todos os intervalos e limites são `HIPÓTESE`.**

#### S1. Pediu cardápio e não pediu
| Toque | Quando | Canal | Objetivo | Abordagem | Encerrar se |
|---|---|---|---|---|---|
| 1 | ~10 a 15 min sem resposta depois do cardápio, e pelo menos {P5-folga} antes do último pedido | WhatsApp (mesma conversa) | Levar ao pedido | Responder às dúvidas prováveis (taxa, tempo) e oferecer ajuda | Sem resposta no turno: fim, sem novo toque |

- **Contexto:** o cliente pediu o cardápio, recebeu e ficou quieto.
- **Objetivo:** tirar a dúvida que provavelmente travou.
- **Abordagem:** informação útil + ajuda para escolher.
- **Mensagem A:** "Conseguiu olhar o cardápio? Se ajudar: para o seu bairro a taxa é {P6}, e o tempo agora está em {P5-faixa do momento}. Me fala o que te interessou que eu monto o pedido."
- **Mensagem B:** "Ficou alguma dúvida no cardápio? Se for para mais de uma pessoa, me diz quantas que eu sugiro uma combinação com o que temos hoje."
- **CTA:** responder com o pedido ou com a dúvida.

#### S2. Perguntou, recebeu resposta e sumiu
| Toque | Quando | Objetivo | Encerrar se |
|---|---|---|---|
| 1 | ~10 a 15 min depois da nossa resposta, no mesmo turno | Completar a resposta e levar ao pedido | Sem resposta no turno |

- **Contexto:** dúvida sobre área, taxa, tempo ou produto.
- **Objetivo:** completar a informação.
- **Abordagem:** trazer um dado novo e útil, nunca só "e aí?".
- **Mensagem A:** "Completando sobre {assunto}: {informação complementar, por exemplo a taxa do bairro, a composição do lanche ou o tempo do momento}. Se quiser já pedir, o cardápio está aqui: {LINK-CARDÁPIO}."
- **Mensagem B** (se a nossa primeira resposta demorou): "Desculpa a demora para responder! Sobre {assunto}: {resposta}. Quando quiser, é só mandar o pedido aqui."
- **CTA:** mandar o pedido.

#### S3. Iniciou o pedido e não confirmou
| Toque | Quando | Objetivo | Encerrar se |
|---|---|---|---|
| 1 | ~5 a 10 min sem resposta ao resumo ou com um dado faltando | Destravar o ponto pendente | Sem resposta no turno, ou desistência |

- **Contexto:** o carrinho chegou ou os itens foram escolhidos, mas falta confirmar, o endereço ou o pagamento.
- **Objetivo:** fechar o pedido.
- **Abordagem:** mostrar o que falta e oferecer solução.
- **Mensagem A:** "Seu pedido está aqui comigo: {resumo}. Ficou faltando só {endereço / forma de pagamento / confirmar}. Quer que eu confirme?"
- **Mensagem B:** "Vi que faltou {item pendente} para fechar. Se travou em alguma coisa (taxa, tempo, pagamento), me fala que eu resolvo."
- **CTA:** confirmar.

#### S4. Pagamento não concluído (só se a P10 disser que há pagamento antecipado)
| Toque | Quando | Objetivo | Encerrar se |
|---|---|---|---|
| 1 | ~5 min depois de enviar os dados de pagamento sem confirmação | Facilitar o pagamento | Pagou, ou disse que desistiu |
| 2 | ~15 min depois do toque 1 | Deixar a porta aberta e encerrar | Fim da cadência |

- **Mensagem toque 1, A:** "Ainda não apareceu o pagamento por aqui. Se deu algum problema, também dá para pagar com {P10-outra forma aceita}. Assim que confirmar, já mando para a cozinha."
- **Mensagem toque 1, B:** "Conseguiu fazer o pagamento? Se preferir, te reenvio os dados: {P10-dados}."
- **Mensagem toque 2, A:** "Vou deixar seu pedido em aberto. Quando quiser finalizar, é só me chamar aqui que eu retomo de onde paramos."
- **Mensagem toque 2, B:** "Sem problema se mudou de ideia. Seu pedido fica salvo aqui na conversa, caso queira retomar."
- **CTA:** pagar, ou chamar quando quiser.
- **Sem prazo inventado e sem "últimas unidades".**

#### S6. Mensagem com a loja fechada
| Toque | Quando | Objetivo | Encerrar se |
|---|---|---|---|
| Automática | Ao receber a mensagem fora do horário | Informar o horário | — |
| 1 | Na abertura seguinte, **só se** a mensagem do cliente tiver menos de 24 h e contiver pergunta ou intenção de pedido | Responder ao que foi perguntado | Sem resposta: fim |

- **Ausência:** "Oi! Agora estamos fechados. Funcionamos {P5-dias e horários}. Assim que abrirmos, respondemos sua mensagem."
- **Abertura A:** "Oi! Abrimos agora. Sobre sua mensagem: {resposta}. Cardápio: {LINK-CARDÁPIO}."
- **Abertura B:** "Bom dia/boa tarde/boa noite! Respondendo o que você perguntou: {resposta}. Se quiser pedir, é só mandar aqui."

#### S7. Pós-entrega e avaliação (somente pedidos do canal próprio)
| Toque | Quando | Para quem | Encerrar se |
|---|---|---|---|
| 1 | ~30 a 60 min depois da entrega confirmada, no mesmo turno e dentro do horário. Se cair fora do horário: na próxima abertura, só se ainda estiver dentro das 24 h; senão, não enviar | **Todos** os pedidos próprios entregues. Exclusões só objetivas: cancelado ou não entregue, pediu para parar, fora da janela | Sempre 1 mensagem; sem segundo toque |

- **Contexto:** pedido entregue.
- **Objetivo:** saber como foi e convidar todos a avaliar.
- **Abordagem:** a mesma mensagem para todos, sem pergunta prévia de satisfação.
- **Mensagem A:** "Oi! Obrigado por pedir com a {NOME-D3} hoje. Se puder, conta como foi no Google; isso ajuda muito uma hamburgueria de família: {LINK-AVALIAÇÃO}. E se qualquer coisa no pedido não saiu certa, é só responder aqui."
- **Mensagem B:** "Seu pedido chegou bem? Sua opinião, seja ela qual for, ajuda outras pessoas da região: {LINK-AVALIAÇÃO}. Algum problema com o pedido? Responde esta mensagem que a gente resolve."
- **CTA:** avaliar no Google.
- **Sem o link** (Perfil ainda não verificado): enviar só "Obrigado por pedir com a gente hoje! Se algo no pedido não saiu certo, é só responder aqui."
- **Frases proibidas:** "se gostou, avalie"; "5 estrelas"; "ganhe", "brinde", "desconto"; "antes de avaliar, fale com a gente"; qualquer pedido feito só depois de uma resposta positiva.
- **Reclamação em andamento:** resolver primeiro. A mensagem padrão não é retirada por causa da insatisfação.
- **Publicar elogio no site** (ENT-02, rec. 6): só com permissão expressa e sem dados que identifiquem a pessoa. Texto: "Podemos publicar seu comentário no nosso site, sem seu nome completo e sem seu telefone?"

#### S9. Cliente recorrente (promocional; só com consentimento SIM registrado; texto final depois de P11 e D5)
| Toque | Quando | Encerrar se |
|---|---|---|
| 1 por ciclo | No máximo a frequência prometida no consentimento ({P11-frequência}). Ponto de partida: no máximo 1 a cada 2 semanas · HIPÓTESE. Depois, derivar da mediana de dias entre pedidos do mesmo cliente (ESTIMADO, quando houver dados) | SAIR, bloqueio, 2 envios seguidos sem nenhuma interação → reduzir ou suspender |

- **Estrutura** (não é texto final): "{Saudação}. {Novidade ou item autorizado pelo dono, P7/D5}. Cardápio: {LINK-CARDÁPIO com {CÓDIGO-BASE}}. Para não receber mais, responda SAIR."
- **Regras:** dentro do horário e fora do pico; sem desconto não autorizado.

#### S10. Inativo (promocional; só com consentimento SIM registrado)
| Toque | Quando | Encerrar se |
|---|---|---|
| 1 | ~4 semanas sem pedido próprio · HIPÓTESE (nicho: ~30 dias) | Pediu, SAIR, bloqueio |
| 2 | ~8 semanas sem pedido · HIPÓTESE | Sem resposta: fim. Nada promocional até novo pedido ou novo contato iniciado pelo cliente |

- **Estrutura** (não é texto final): "{Saudação}. Faz um tempo que você não pede com a gente. {Novidade real, se houver; P7}. Cardápio: {LINK com {CÓDIGO-BASE}}. Para não receber mais, responda SAIR."
- **Proibido:** desconto, "sentimos sua falta, só hoje", escassez.

**Se a ferramenta for a Platform:** S9 e S10 viram modelos da categoria marketing, com a saída no texto.

### Artefato 5. Consentimento: como pedir e registrar
- **Quando:** depois do passo 4 do atendimento (pedido confirmado), em mensagem separada. Também quando o cliente chegar pelo QR ou cartão com a mensagem pré-preenchida "Quero receber novidades"; nesse caso, confirmar com o mesmo texto.
- **Texto (versão v1; o registro guarda a versão):**
  > Uma última pergunta, sem compromisso: você quer receber novidades e o cardápio da {NOME-D3} aqui no WhatsApp? No máximo {P11-frequência máxima definida pelo dono}. Para parar, é só responder SAIR a qualquer momento. Se quiser, responde SIM. Se não quiser, tudo certo: isso não muda nada no seu pedido.
- **Vale como consentimento:** só a resposta afirmativa clara ("SIM", "quero").
- **Não vale:** silêncio, emoji ambíguo, "ok" ao resumo do pedido, caixa pré-marcada no site, ou consentimento como condição para pedir.
- **Resposta ao SIM:** "Combinado! Você vai receber novidades da {NOME-D3} por aqui. Para parar, é só mandar SAIR."
- **Registro em `data/imports/`** (fora do Git; nunca no relatório):
  - código do contato;
  - data e hora;
  - canal;
  - versão do texto;
  - resposta;
  - origem (pedido próprio, QR);
  - data e hora de revogação, se houver.
- **No app:** etiquetas "Autorizou novidades" e "Não quer novidades".
- **Base existente (P11):** só entra em S9 ou S10 se o consentimento anterior for demonstrável (texto, data, resposta). Caso contrário, a única forma de entrar é o cliente voltar a falar e responder SIM.
- **Contatos vindos do iFood:** nunca (R14).

### Artefato 6. Regras de histórico e encerramento
- **Palavras de parada:** "parar", "pare", "sair", "não quero", "chega", "não manda mais", "descadastrar", "remover", ou qualquer pedido equivalente. Também bloqueio ou denúncia percebidos.
  - **O que fazer:** responder uma única vez — "Pronto, você não vai mais receber novidades nossas. Se quiser pedir, é só chamar aqui." — trocar a etiqueta e registrar a data e hora da revogação.
  - **Nunca mais mensagem iniciada pela loja.** Atendimento só se o cliente voltar a escrever.
- **"Não quero" durante um pedido:** encerrar com cordialidade, sem retomada.
- **Toda cadência tem fim** (Artefato 4). Sem resposta = fim; nunca "reiniciar" a cadência.
- **Antes de cada toque:** ler a conversa; não repetir variação; conferir horário, janela de 24 h e etiqueta.
- **Pedido de exclusão de dados:** registrar e levar ao dono (`security.md`); a equipe não resolve sozinha.

### Artefato 7. Métricas e coleta sem dados pessoais
**Planilha de turno** (só contagens; uma linha por turno):

| Data | Turno | Conversas iniciadas | Só área/horário | Pedidos confirmados vindos de conversa | Toques S1 / S2 / S3 / S4 | Pedidos após toque S1 / S2 / S3 / S4 | Pós-entrega S7 enviadas | Consentimento pedido / SIM | SAIR recebidos | Tempo até a 1ª resposta (min) de 5 conversas ao acaso |
|---|---|---|---|---|---|---|---|---|---|---|

- **Fórmulas:** as do bloco Indicadores (seção 8). A mediana usa as amostras da semana.
- **Avaliações:** contagem semanal no Perfil (PÚBLICO), dividida pelos pedidos próprios entregues (caixa).
- **Recompra própria:** calculada a partir de `data/imports/` (código do cliente × pedidos confirmados). Só o resultado agregado sai para relatório.
- **Leitura correta:** recuperação conta só pedido confirmado (R1). Comparar sempre os mesmos dias da semana com a semana base. Pedido "recuperado" que aconteceria de qualquer forma é o viés principal; por isso o teste com semana base ou dias alternados (HF1).

---
**Fontes consultadas nesta entrega (2026-12-12):**
- [Política de Mensagens do WhatsApp Business (atualizada em 23/09/2026)](https://whatsappbusiness.com/pt-br/policy/)
- [Getting opt-in, WhatsApp Business Platform, Meta for Developers](https://developers.facebook.com/docs/whatsapp/overview/getting-opt-in)
- [Template categorization, Meta for Developers](https://developers.facebook.com/documentation/business-messaging/whatsapp/templates/template-categorization)
- [Pricing on the WhatsApp Business Platform, Meta for Developers](https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing)
- [Recursos do app WhatsApp Business](https://whatsappbusiness.com/pt-br/products/business-app-features/)
- Apareceram nas buscas e não foram usados como base: Sinch, Wati, SleekFlow, Respond.io e Kommo. Confirmaram de forma independente a mudança de preço de 01/10/2026, depois verificada na página da Meta.
- [Lei 13.709/2018 (LGPD)](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm), referência da Skill.

---

## Validação do orquestrador (2026-12-12)
| Verificação | Resultado |
|---|---|
| Nove campos do protocolo + referência a PED-05, ENT-02 e ENT-04 | OK |
| Números com rótulo | OK. Intervalos (5–15 min, 30–60 min, 2/4/8 semanas) e limites de toques marcados `HIPÓTESE`; regras do canal e preços da Platform como `PÚBLICO` com fonte e data; nenhum horário, taxa, tempo ou forma de pagamento inventados (placeholders P5, P6, P7, P10, P11) |
| Cadências de pedido em minutos no mesmo turno; recompra em semanas | OK (S1–S4, S6 em minutos; S9–S10 em semanas) |
| Mensagem promocional sem condição de consentimento | Nenhuma. S9 e S10 exigem SIM registrado e demonstrável; base antiga só com consentimento demonstrável |
| iFood | OK. Contatos do iFood fora de toda cadência (S11); pós-venda só para pedidos próprios |
| Avaliações | OK. Mensagem única para todos, sem incentivo, sem filtro, com lista de frases proibidas |
| Ética e pressão | OK. Máximo de 1 toque (S4: 2), encerramento definido, sem urgência, escassez ou desconto; tempo de entrega sempre o real do momento |
| Capacidade | OK. Retomadas suspensas quando a cozinha não cumpre o tempo informado |
| Dados pessoais | OK. Planilha de turno só com contagens; contatos e consentimentos em `data/imports/` |
| Registro do pedido | OK. Integra o registro de caixa da ENT-03 (1.3) e o código da ENT-04 (Artefato 7); origem declarada separa Google anúncio × Maps e Instagram anúncio × orgânico |
| **Conflito confirmado pelo orquestrador** | `niches/hamburgueria/followup.md` (linha 13: "pedir avaliação se positivo") e `.claude/skills/intelligent-followup/SKILL.md` (linha 93: "só depois de experiência positiva confirmada") conflitam com a política 7400114. A resolução da ENT-05 (pedir a todos) vale para este cliente. A correção dos dois arquivos fica fora de `clients/` e **depende de aprovação do responsável** (não feita nesta sessão) |
| **Ressalva 1: base legal do S7** | O S7 está como "atendimento ligado ao pedido". Como o pedido de avaliação não é estritamente necessário à entrega, registrar no consolidado a base legal pretendida (legítimo interesse, art. 7º, IX, com respeito ao SAIR) para o dono validar; até lá, quem pediu para parar fica fora do S7 (já previsto) |
| **Ressalva 2: `{CÓDIGO-BASE}`** | Mais um código a unificar no padrão único (ressalva 2 do G3) |
| **Ressalva 3: novas decisões** | D-F1 a D-F7 e as perguntas complementares (formas de pagamento, quem atende, quem confirma o pagamento) entram na lista de próximos passos do consolidado |
