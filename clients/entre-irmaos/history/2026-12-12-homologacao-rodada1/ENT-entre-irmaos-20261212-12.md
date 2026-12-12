---
tipo: ENTREGA
id: ENT-entre-irmaos-20261212-12
responde_a: PED-entre-irmaos-20261212-12
rodada: 1
cliente: entre-irmaos
especialista: marketing-strategist (Skill marketing-strategy)
status: parcial
confianca: media   # média na direção estratégica; baixa em todos os números (0 dados CONFIRMADO)
nivel_de_acao: recomendar
requer_aprovacao: sim
depende_de: [ENT-entre-irmaos-20261212-11, ENT-entre-irmaos-20261212-02]
---

<!-- Registrada pelo growth-orchestrator a partir da resposta do marketing-strategist (o especialista não escreve arquivos). O texto do especialista está reproduzido abaixo; a seção "Validação do orquestrador" é do orquestrador. -->

## Resumo executivo
A rodada 0 tratava a fricção do canal próprio como gargalo. Ela agora é uma alavanca dentro de um gargalo maior, a **demanda de delivery**. O maior grupo de clientes da loja já existe: é o balcão. Só ~30 pedidos/mês viram entrega (`HIPÓTESE` sobre a unidade), e ninguém sabe quantos deles vêm dos R$ 600/mês de mídia. A estratégia tem três frentes:
1. **Medir o pedido confirmado por origem a partir de agora**, para que a verba atual passe a ter custo por pedido medido.
2. **Usar as alavancas sem verba.** O balcão vira fonte de pedidos de delivery em ocasiões novas, e o canal próprio publica a área, que já é conhecida.
3. **Manter o iFood como descoberta, sem promoção**, porque a margem dele pode ser nula nos lanches baratos.

Nesta etapa a verba fica **avaliada, não aumentada**. Ela só cresce por **decisão do dono**, quando o custo por pedido confirmado medido ficar abaixo de CPP_max = M × f.

Há uma conta que importa para a expectativa do dono. Com a verba atual, a mídia sozinha só cobre os +120 pedidos/mês da meta (5 × 30 − 30 = 4 × 30) se custar no máximo R$ 5 por pedido (`ESTIMADO`: 600 ÷ 120). Portanto a meta 5x depende principalmente das alavancas sem verba e, depois, de uma decisão de verba bem medida. A margem por pedido de um lanche, antes de embalagem, entrega e taxa, vai de ≥ R$ 5,90 a ≤ R$ 32,90 no canal próprio e de ≥ −R$ 1,87 a ≈ R$ 17,03 no iFood (`ESTIMADO`).

## 1. Contexto
- **Pergunta (PED-12):** que estratégia leva os pedidos de delivery confirmados a 5 × B em 3 meses, com margem positiva por pedido em cada canal e dentro da capacidade; que restrições valem para E3, E4 e E5, incluindo a verba atual.
- **Objetivo de negócio:** pedidos de delivery confirmados = 5 × B · `DECLARADO` (dono, via Eliasaf, 2026-12-12, resposta 12). O prazo de 3 meses é `HIPÓTESE` (S8). Também é S8 se o iFood entra em B. **Métrica de controle:** margem por pedido por canal, e não ROAS.
- **Base:** ENT-11, aprovada no G1, com as condições de Eliasaf (2026-12-12): a verba atual é avaliada como recomendação ao dono, o PGI não muda orçamento, e qualquer aumento fica condicionado à medição e marcado como **decisão do dono**.
- **Restrições consideradas:** capacidade declarada de 100 pedidos/h, a confirmar (entregadores, atendimento, dias e horários estão abertos, S3); área de 6 bairros declarada; nenhuma oferta nova autorizada; consentimento sem prova; capacidade financeira desconhecida.
- **Etapa 2 (concorrência):** continua sem execução. Não há nenhuma afirmação sobre concorrentes nesta entrega (competitor-research, Fase 5).
- **Fora do escopo, como pedido:** estrutura de campanhas, palavras-chave, textos, mudança de orçamento e chatbot.

## 2. Diagnóstico
Nível de evidência: **provável** para o gargalo (dados `DECLARADO`); **hipótese** para o efeito de cada alavanca.

**O que a ENT-11 muda na estratégia da rodada 0 (ENT-02):**

| Elemento da ENT-02 | Situação na rodada 1 | Motivo |
|---|---|---|
| Tese "fricção no canal próprio" | **Muda**: a fricção vira alavanca secundária (H1) dentro do gargalo de demanda | ENT-11 |
| iFood como "fonte de descoberta e volume" com dependência a reduzir (H5) | **Muda**: o iFood vira **canal de descoberta com margem menor e sem promoção**. Não há dependência a reduzir | iFood no 1º mês · `DECLARADO` |
| Migração da recompra iFood → próprio como alavanca central | **Cai de peso**: o volume do iFood é desconhecido e provavelmente pequeno. A alavanca central passa a ser **balcão → delivery** (H7) | Resposta 2 |
| Mídia paga com verba zero até V1–V6 | **Muda**: a verba existe (R$ 600/mês). V1–V6 valem para verba **nova**. A verba atual ganha portões próprios (VA1–VA4, Artefato 6) | Resposta 8; G1 |
| Medir antes de tudo; Business Profile antes de pesquisa paga; ofertas sem desconto; consentimento; homônimo | **Mantidos** | ENT-02 R1, R8, R9, R10, R12 |
| Posicionamento (ENT-02 Art. 2) e checklist local (Art. 5) | **Mantidos**, com a área preenchida | Resposta 6 |

**Problema:** o produto vende presencialmente (o balcão é a maior parte), mas o delivery não acontece. O cliente do balcão não tem caminho visível para pedir em casa (H7). Quem chega ao canal próprio precisa perguntar área, horário e taxa (H1). A verba roda sem saber se gera pedido nem se cai nos 6 bairros (H6).

**Oportunidade:** as alavancas mais baratas são as que mais tocam o gargalo: balcão → delivery, publicar a área (já conhecida) e o Business Profile. Elas não exigem verba nova e preparam o terreno para que qualquer decisão futura de verba seja medida.

**Novo risco estratégico, que a rodada 0 não via: canibalização.** A meta é em pedidos de **delivery**. Se o delivery crescer porque o cliente do balcão troca a visita pela entrega, a meta "sobe" e a margem total pode **cair**: o delivery adiciona embalagem e entrega, e no iFood adiciona 30%. A estratégia mira **ocasiões novas**, ou seja, dias em que o cliente não viria ao balcão. Por isso o freio passa a ser o total da loja (balcão + delivery) e a margem total, não só o delivery (R4 revisada).

**Escala:** bloqueada para verba nova até V1–V6. A capacidade da cozinha não limita a meta, mas entregadores e atendimento seguem abertos (S3).

## 3. Dados utilizados
| Dado | Valor | Origem | Fonte | Período |
|---|---|---|---|---|
| Canal principal | Balcão, "a maior parte" | DECLARADO | Dono, via Eliasaf, 2026-12-12 (resp. 2) | atual |
| Pedidos de delivery pelo WhatsApp/site (B_W) | ~30; "por mês" é HIPÓTESE | DECLARADO / HIPÓTESE | Idem (resp. 2 e 6 + esclarecimento) | último mês (HIPÓTESE) |
| iFood | 1º mês; volume I sem dado; comissão 30% | DECLARADO | Idem (resp. 2 e 4) | atual |
| Custo do "maior lanche" | R$ 20,00 (provável CMV do Mais Que Abundante) | DECLARADO / HIPÓTESE | Idem (resp. 4) | atual |
| Preços dos 10 hambúrgueres | R$ 25,90 a R$ 52,90 (Mais Que Abundante 52,90; Pão Nosso 25,90) | PÚBLICO | Site, `/cardapio/`, 2026-12-12 | — |
| Preço no iFood | Não verificado (S10) | — | — | — |
| Capacidade | Até 100 pedidos/h | DECLARADO (a confirmar) | Idem (resp. 5) | — |
| Área | Vila Itaim, Jardim Romano, Vila Nova Itaim, Vila Seabra, Jardim Silva Teles, Vila Aymoré | DECLARADO | Idem (resp. 6) | — |
| Localização dos bairros | Jardim Romano confirmado na divisa Itaim Paulista/Jardim Helena. Vila Aymoré aparece como "Vila Aimore"/"Jardim Aimoré" junto ao Jardim Romano. Jardim Silva Teles citado sem distrito claro. Vila Seabra não localizada | PÚBLICO (inconclusivo) | Wikipedia "Jardim Romano (CPTM)"; [Prefeitura SP, PA-MP](https://gestaourbana.prefeitura.sp.gov.br/wp-content/uploads/2018/02/PA-MP.pdf); [QuintoAndar, Extremo Leste](https://www.quintoandar.com.br/guias/?p=495162); [Zap Imóveis, guia de bairros](https://www.zapimoveis.com.br/guia-de-bairros/sp+sao-paulo/) | consulta 2026-12-12 |
| Mídia atual | Meta R$ 450/mês + Google R$ 150/mês = R$ 600 | DECLARADO (soma ESTIMADO) | Idem (resp. 8) | mensal |
| Planos do iFood (referência secundária) | Fontes secundárias citam 12% (loja entrega) ou 23% (iFood entrega), mais ~3,2% de pagamento online e mensalidade fixa. As fontes divergem entre si, e o Portal do Parceiro não foi consultado | PÚBLICO (secundário, não oficial) | [Serasa](https://www.serasa.com.br/blog/abrir-loja-no-ifood/); [Plusdin](https://plusdin.com.br/vender-no-ifood/); [Remessa Online](https://www.remessaonline.com.br/blog/como-vender-no-ifood/); [Bling, fev/2026](https://blog.bling.com.br/como-precificar-no-ifood/) | consulta 2026-12-12 |
| Atendimento | Uma atendente responde a maior parte | DECLARADO / HIPÓTESE | Idem (resp. 10) | — |
| Base | Contatos guardados; autorização sem prova | DECLARADO | Idem (resp. 11) | — |
| Itens além dos hambúrgueres | "os mesmos do site"; abas vazias | DECLARADO / PÚBLICO | Resp. 7; site, 2026-12-12 | — |

**Leitura dos 30% do iFood:** o percentual declarado não bate com nenhum dos planos citados nas fontes secundárias. **HIPÓTESE:** os 30% incluem a entrega feita pelo iFood e a taxa de pagamento. Se for assim, o pedido do iFood **não** tem custo de entrega para a loja, e a vantagem do canal próprio diminui (conta no Artefato 3). Como testar: S2 e o contrato ou Portal do Parceiro. Essas fontes não sustentam recomendação sozinhas.

## 4. Recomendações
| # | Recomendação | Plano de execução | Recursos | Nível de ação | Requer aprovação? |
|---|---|---|---|---|---|
| 1 | **Medir já, incluindo o balcão.** Registrar cada pedido de delivery confirmado com canal, valor, bairro e código `Ref` (padrão único da rodada 0), mais a **contagem e o valor diário do balcão**, necessários para o freio de canibalização | Registro e planilha de turno da rodada 0 (99-plano, ações 1–2), com uma coluna nova "balcão: pedidos e valor do dia" | Equipe da loja. Tracking **sem especialista ativo** (orquestrador, parcial) | recomendar | sim (dono, D1) |
| 2 | **Verba atual: manter o nível declarado, sem aumento, enquanto VA1–VA4 rodam** (Artefato 6). A E3/E4 audita configuração e destino (S5). Se a auditoria achar desperdício evidente (geografia fora dos 6 bairros, Itaim Bibi, objetivo de alcance), recomenda ao dono **corrigir a configuração ou pausar essa parte**. A decisão é do dono; o PGI não executa | PED-13 e PED-14 com os briefings do Artefato 9 | Dono (S5); E3, E4 | recomendar | sim (decisão do dono, D7) |
| 3 | **Balcão → delivery em ocasiões novas (H7), sem incentivo.** Material no balcão (cartão ou cartaz com QR para o cardápio do site, WhatsApp, lista dos 6 bairros, horário). No caixa, oferecer salvar o WhatsApp com consentimento registrado, separado da compra | Código `Q-2` (Artefato 6). Textos com copy **sem especialista ativo**. Fluxo de consentimento pela E5 | Dono; equipe do caixa; impressão (custo PENDENTE) | recomendar | sim |
| 4 | **Publicar agora a área (6 bairros)** no site, no perfil do WhatsApp, no Business Profile e no Instagram oficial. Horário depois da S3; taxa depois da S2 | Mesmos valores em todos os canais (ENT-02 Art. 5) | Quem administra o site (S6) | recomendar | sim |
| 5 | **Business Profile completo** antes de qualquer decisão sobre a pesquisa paga atual, com área de serviço = 6 bairros e "Vila Itaim, Zona Leste" | Checklist ENT-04 rodada 0, Art. 1 | Dono (S6) | recomendar | sim |
| 6 | **iFood: manter presença, sem cupom, promoção ou anúncio pago** até haver M_iFood por item (S2, S10). Não levar ao iFood o cliente que já pede no canal próprio: no site, o WhatsApp vem primeiro e o link do iFood continua visível (D-G3 da rodada 0) | Decisão de canal; D4 (preço) com o dono | Dono | recomendar | sim (D4) |
| 7 | **Cardápio completo com o que já existe (S4).** Hoje ele aumenta a margem por pedido, e a margem paga o custo de aquisição | ENT-02 rec. 3, mantida | Quem administra o site | recomendar | sim |
| 8 | **Combos só como proposta a testar**, depois de S2, S4 e D5. Nenhum desconto | ENT-02 Art. 3, mantido | Dono | recomendar | sim (D5) |
| 9 | **Aumento de verba: só por decisão do dono**, depois de VA1–VA4 e V1–V6, com teto por fórmula (Artefato 6). Nenhum valor em reais é proposto | Revisão quando houver ≥ N_min pedidos com `Ref` | Dono; E3/E4 | recomendar | sim (D8) |
| 10 | **Base antiga: nada promocional, e nenhum disparo, nem para pedir consentimento**, até S7 e validação da base legal. Base nova formada só com consentimento registrado | E5 | Equipe; responsável (base legal) | recomendar | sim |

## 5. Justificativas
| # | Por que | Dados que sustentam | Alternativa descartada e motivo |
|---|---|---|---|
| 1 | Sem registro não há custo por pedido nem B. Sem contar o balcão, a canibalização fica invisível | ENT-11; resp. 2 e 3 | Medir só o delivery: a meta poderia "subir" com a margem total caindo |
| 2 | A verba já roda. Pausar sem dado pode cortar pedidos reais, e aumentar sem dado viola "gargalo antes de orçamento" | Resp. 8; G1 | Pausar tudo já: decisão às cegas. Aumentar: proibido pelas condições do G1 |
| 3 | O balcão é o maior grupo de clientes e o produto já está provado com ele. É o público de menor custo de aquisição para o delivery (`HIPÓTESE`) | Resp. 2 | Mídia para público frio primeiro: mais cara e sem medição |
| 4 | A área é o dado de fricção que já existe. Publicá-la tira uma pergunta de cada conversa (H1) | Resp. 6; site sem área · `PÚBLICO` | Esperar S2/S3 para publicar tudo junto: atrasa sem motivo |
| 5 | Intenção local grátis antes da paga | ENT-02 R9 | Escalar a pesquisa paga atual: paga pelo que pode ser grátis |
| 6 | Com 30% de comissão, lanches de até R$ 28,57 têm margem ≤ 0 no iFood se o CMV for R$ 20 (Artefato 3) | Resp. 4; site | Cupom no iFood para ganhar volume: pode gerar pedidos com prejuízo |
| 7 | A meta é volume, mas o CPP_max cresce com a margem por pedido | ENT-11, H3 | Ignorar o cardápio: limita o CPP_max |
| 9 | O teto de verba precisa vir da margem e da capacidade, não de um número redondo | `marketing-standards.md` | Sugerir um valor: proibido sem M, f e capacidade financeira |
| 10 | Consentimento declarado sem prova não é demonstrável (LGPD) | Resp. 11; `security.md` | Usar a base "porque autorizaram": risco legal |

## 6. Hipóteses
| Hipótese | Como testar | Métrica | Duração (HIPÓTESE) | Critério de sucesso |
|---|---|---|---|---|
| H6. A verba atual gera pedidos com CPP acima do CPP_max | VA1–VA4: auditoria S5 + `Ref` por anúncio | Investimento ÷ pedidos confirmados com `Ref` M/G | ≥ 2 semanas e N ≥ N_min | CPP ≤ CPP_max fora da faixa inconclusiva CPP_max × (1 ± 1/√N) |
| H7. Material e convite no balcão geram pedidos de delivery **incrementais** | `Q-2` no registro; balcão diário em paralelo | Pedidos de delivery `Q-2`/mês; balcão nos mesmos dias da semana | 4 semanas | `Q-2` > 0 e crescendo, **sem queda** do balcão nos mesmos dias |
| H1. Publicar a área reduz as perguntas e aumenta a conversão | Planilha de turno antes e depois | % de conversas só sobre área/horário; conversa → pedido | 1 + 2 semanas | % cai e conversão sobe, com o mesmo mix de dias |
| H4. O Business Profile completo traz pedidos `P` | Registro | Pedidos com `Ref P` ou origem declarada Google/Maps | 4 semanas | Acima de zero e crescendo |
| HM. A margem do iFood é ≤ 0 nos lanches baratos | S2 (CMV por item), S10 (preço) | M_iFood por item | Resposta do dono | Lista de itens com M_iFood > 0 |
| HT. Uma trajetória linear até 5B é viável | Registro mensal | P_delivery(mês k) ÷ B | 3 meses | Mês 2 ≥ 2,5 × B. Abaixo disso, revisar prazo ou meta com o dono |
| HA. Uma atendente para balcão e WhatsApp limita a conversão no pico | S3 + mediana da 1ª resposta por janela | Mediana por janela; conversão por janela | 1 semana | Sem piora da conversão no pico |

## 7. Riscos
| Risco | Probabilidade | Impacto | Mitigação |
|---|---|---|---|
| Delivery cresce canibalizando o balcão, e a margem total cai | média | alto | R4 revisada (freio no total da loja), R22, coluna do balcão no registro |
| "30" não ser por mês, o que muda B e a meta | média | alto | Tudo como 5 × B; S1 antes de qualquer número fechado |
| Meta 5x irreal em 3 meses só com alavancas sem verba | média | alto | Checkpoint do mês 2 (HT); se ficar abaixo, levar ao dono a escolha entre prazo e verba condicionada (D8) |
| Crescer pelo iFood com margem ≤ 0 | média | alto | R21; só pedidos com margem positiva contam como sucesso (R24) |
| Verba atual seguir sem medição | alta | médio | VA2 (Ref já); auditoria S5 |
| Entregadores ou atendimento limitarem antes da cozinha | média | alto | R6 revisada (C_ociosa = mínimo dos três, descontando o balcão); S3 |
| Público fora dos 6 bairros, Itaim Bibi ou bairro homônimo | alta se não houver revisão | médio | R7, R8 ampliada; checar homônimos de cada bairro antes de usar como termo |
| Base sem prova usada para promoção | média | alto | R12 revisada |
| Equipe não registrar | média | alto | Registro mínimo; sem registro, nenhuma decisão de verba |

## 8. Indicadores
| Indicador | Tipo | Linha de base e origem | Meta | Prazo |
|---|---|---|---|---|
| Pedidos de delivery confirmados/mês por canal | negócio | WhatsApp ~30 (DECLARADO/HIPÓTESE); iFood sem dado | 5 × B (DECLARADO) | 3 meses (HIPÓTESE) |
| Margem por pedido por canal (M_próprio, M_iFood) | negócio | só faixa (ESTIMADO, Artefato 3) | > 0 em todo canal; ≥ margem mínima (D2) | após S2 |
| Margem total da loja = Σ pedidos_c × M_c (incluindo balcão) | negócio | sem dado | não cair enquanto o delivery cresce | contínuo |
| Pedidos totais da loja (balcão + delivery), mesmos dias | negócio (freio) | sem dado | ≥ base | contínuo |
| CPP confirmado da verba atual (Meta, Google) | negócio | sem dado | ≤ CPP_max_próprio | após VA2 |
| Pedidos de delivery com origem balcão (`Q-2`) | negócio | 0 (não existe caminho hoje, HIPÓTESE) | crescer | 4 semanas |
| Ticket médio por canal | negócio | sem dado | medir | semana 2 |
| % de conversas só sobre área/horário | apoio | sem dado | cair | 2 semanas após publicar |
| Conversão conversa → pedido | apoio | sem dado | subir | 2 semanas após publicar |
| Consentimentos novos registrados | apoio | 0 demonstráveis | crescer | 4 semanas |

## 9. Próxima ação
- **O quê:** submeter esta ENT ao portão G2. Depois, emitir PED-13 (Meta), PED-14 (Google) e PED-15 (follow-up) com os briefings do Artefato 9, e enviar ao dono S1–S3, e em seguida S5. · **Quem:** orquestrador · **Depende de:** aprovação no G2 (Eliasaf) · **Quando:** nesta sessão.

## Lacunas
| Dado que falta | Impacto na recomendação | Quem pode fornecer |
|---|---|---|
| S1: pedidos/mês por canal; unidade dos 30; volume do balcão | B, meta numérica, freio de canibalização | Dono |
| S2: CMV dos mais vendidos, embalagem, custo de entrega, taxa de pagamento, taxa de entrega cobrada; o que os 30% incluem | M_c e CPP_max fechados | Dono |
| S3: dias, horários, entregadores, atendentes; o que os 100/h incluem | C_ociosa, janelas de veiculação e de mensagens | Dono |
| S4: itens e preços além dos hambúrgueres | Cardápio, ticket, combos | Dono |
| S5: exportações de 30 dias (Meta, Google) | VA1; posição sobre a verba atual | Dono |
| S7: prova de consentimento | Recompra | Dono |
| S8: a meta inclui o iFood? prazo | Composição de B; canal prioritário | Dono |
| S10: preço no iFood | M_iFood | Dono ou leitura pública (PGI) |
| D2: fração f e margem mínima | CPP_max | Dono |
| Localização de Vila Seabra, Jardim Silva Teles, Vila Aymoré/Aimoré e homônimos | Geografia e termos de bairro | Leitura pública (orquestrador) |
| Termos atuais do parceiro iFood e plano contratado | Material no pedido iFood; custo de entrega no iFood | Dono (contrato) / orquestrador |

## Dependências e conflitos
- **Tracking: sem especialista ativo (Fase 2).** VA2, V1, V6 e o código `Q-2` dependem dele. Fica com o orquestrador, como parcial.
- **Copy: sem especialista ativo (Fase 2).** Material do balcão, textos de área e ângulos de anúncio ficam descritos, sem texto final.
- **Financeiro: sem especialista ativo (Fase 3).** M_c, CPP_max, mensalidade do iFood e teto de verba saem só como fórmula e faixa.
- **Competitor-research (Fase 5):** a etapa 2 continua não executada.
- **Conflito "meta em pedidos de delivery × margem total":** resolvido com R4 revisada e R24. A meta só conta pedidos com M > 0, e o freio é o total da loja.
- **Conflito "verba atual × nenhuma verba antes de medir" (ENT-02 R2):** resolvido pelo G1. R2 foi revisada: VA1–VA4 para a verba atual e V1–V6 para verba nova.
- **Conflito "uma atendente × follow-up e balcão":** a E5 não pode desenhar cadências que dependam de mais tempo de atendimento do que S3 mostrar (R6).
- **Chatbot:** fora do escopo (R20). A E5 trabalha com o app WhatsApp Business.

## Aprovações necessárias
- [ ] D1. Definição de pedido confirmado (pago ou entregue) e registro com a coluna do balcão.
- [ ] D2. Fração f da margem aceita em aquisição e margem mínima por pedido.
- [ ] D3. Grafia única do nome (o Instagram oficial já foi respondido: @entreirmaosburguers.oficial · `DECLARADO`).
- [ ] D4. Preço igual ou diferente entre iFood e canal próprio (decisão do dono, registrada).
- [ ] D5. Combos e upgrades: composição, preço e autorização de teste. Nenhum desconto é proposto.
- [ ] **D6 (nova).** A meta 5x conta o iFood? (S8.) Define B = B_W ou B_W + I.
- [ ] **D7 (nova). DECISÃO DO DONO:** o que fazer com a verba atual depois da auditoria E3/E4 (manter, corrigir configuração ou pausar parte). O PGI só recomenda.
- [ ] **D8 (nova). DECISÃO DO DONO:** qualquer aumento de verba, só depois de VA1–VA4 e V1–V6, com valor definido pelo dono dentro do teto por fórmula.
- [ ] Publicar a área (6 bairros) nos canais; horário e taxa depois de S3 e S2.
- [ ] Material e convite com consentimento no balcão.
- [ ] Business Profile (edição pelo dono).

## Artefatos

### Artefato 1. Tese estratégica (revisada)
1. O dinheiro que falta está no delivery que não acontece. O balcão, maior canal, prova que o produto vende, mas só ~30 pedidos/mês (`HIPÓTESE`) viram entrega, e ninguém sabe se os R$ 600/mês de mídia geram algum deles.
2. Ele não vem porque o cliente do balcão não tem caminho para pedir em casa, o canal próprio esconde área, horário e taxa, e a verba roda sem medir pedido e sem garantia de cair nos 6 bairros.
3. A jogada: medir o pedido por origem já, incluindo a verba atual; levar os clientes do balcão ao delivery em ocasiões novas; tirar a fricção do canal próprio; e usar o iFood como descoberta, sem promoção até a margem dele ser conhecida. A verba só cresce, por decisão do dono, quando o custo por pedido confirmado medido ficar abaixo do CPP_max.

**Posicionamento:** mantido da ENT-02 Art. 2 ("hambúrguer artesanal de família, da Vila Itaim, Zona Leste, feito para compartilhar"), agora com a promessa operacional "entregamos em [6 bairros]". O tema de fé continua só no tom (R13).

### Artefato 2. Mapa de canais (com margem e papel na meta)
| Canal | Papel na meta 5 × B | Margem por pedido de 1 lanche, antes de embalagem, entrega e taxa (ESTIMADO, Art. 3) | Prioridade | Métrica que decide | Condição para receber verba |
|---|---|---|---|---|---|
| Balcão | **Fonte de clientes de delivery** (H7), sem contar na meta | ≥ 5,90 a ≤ 32,90 (sem entrega) | 1 (sem verba) | Pedidos `Q-2`; balcão nos mesmos dias (freio) | Não recebe verba; impressão a cargo do dono |
| WhatsApp/site (canal próprio) | **Destino principal da meta**: conversão e recompra | ≥ 5,90 a ≤ 32,90, + F − E − Emb − tp | 1 | Pedidos confirmados; M_próprio | Não recebe verba direta; é o destino da mídia |
| Business Profile / Maps | Intenção local sem verba | = canal próprio | 1 (sem verba) | Pedidos `P` / origem Google/Maps | Não se aplica |
| iFood | **Descoberta de clientes novos com margem menor**; entra na meta só se D6 = sim | ≥ −1,87 a ≈ 17,03, − Emb (− E se a loja entregar) | 2 (manter, sem promoção) | Pedidos confirmados; M_iFood por item; nota | Nenhuma verba, cupom ou anúncio até M_iFood > 0 por item (R21) |
| Instagram orgânico oficial | Prova, apetite, vizinhança | = canal próprio | 2 | Pedidos com origem Instagram (`S` ou declarado) | Não se aplica |
| Meta Ads (R$ 450/mês atuais) | Demanda local nos 6 bairros; contribuição possível = 450 ÷ CPP_M | M_próprio − CPP_M | 2 (em avaliação) | CPP confirmado ≤ CPP_max_próprio | Atual: VA1–VA4. Aumento: V1–V6 + D8 |
| Google Ads (R$ 150/mês atuais) | Demanda existente; contribuição possível = 150 ÷ CPP_G | M_próprio − CPP_G | 2 (em avaliação; Perfil antes) | CPP confirmado ≤ CPP_max_próprio | Atual: VA1–VA4 + R9. Aumento: V1–V6 + D8 |
| Base com consentimento | Recompra (pesa na meta a partir do 2º mês, HIPÓTESE) | = canal próprio | 2 (bloqueada para promoção) | Pedidos `B`; recompra | Só com consentimento demonstrável (R12) |
| Indicação | Apoio | = canal próprio | 3 | Origem declarada | Sem programa de incentivo |
| Performance Max, remarketing, chatbot | — | — | Fora | — | PMax só com CPP provado; chatbot em fase futura (R20) |

**Deslocamento entre canais (regras):** (a) não empurrar o cliente do canal próprio para o iFood: cada pedido deslocado custa 0,30 × P − (F − E) + tp(P + F) de margem quando a entrega do iFood é do iFood (Art. 3); (b) balcão → delivery só em ocasião nova; (c) iFood → próprio na recompra só com material permitido pelos termos (R14).

### Artefato 3. Margem por pedido e CPP_max por canal
> Financeiro **sem especialista ativo** (Fase 3). Tudo `ESTIMADO`, com a conta. Os preços são `PÚBLICO` (site, 2026-12-12); o custo de R$ 20 e os 30% são `DECLARADO` (resp. 4); "preço do iFood = preço do site" é `HIPÓTESE` (S10); "CMV de todo lanche ≤ R$ 20" é `HIPÓTESE`.

**Fórmulas**
- M_próprio = P + F − CMV − E − Emb − tp × (P + F)
- M_iFood = P × (1 − 0,30) − CMV − Emb − E_loja (E_loja = 0 se o iFood entrega, `HIPÓTESE`, S2)
- Margem do canal iFood no mês = Σ M_iFood − mensalidade fixa (valor a confirmar no contrato; as fontes secundárias divergem)
- **CPP_max_c = M_c × f** (f = D2; com f = 1 o pedido empata e não deixa lucro)
- Preço mínimo para M_iFood > 0, antes de Emb: P > CMV ÷ 0,70. Com CMV = R$ 20: P > R$ 28,57 (20 ÷ 0,70)

Legenda: P = preço dos itens; F = taxa de entrega cobrada; E = custo de entrega; Emb = embalagem; tp = taxa de pagamento; CMV = custo dos insumos.

**Faixa com os dados declarados (pedido de 1 lanche; ainda faltam F, E, Emb e tp):**
| Caso | Conta | M antes de Emb, E, tp | CPP_max f = 1 (teto) | f = 0,5 (ilustrativo) | f = 0,25 (ilustrativo) |
|---|---|---|---|---|---|
| Mais Que Abundante, próprio | 52,90 − 20,00 | ≤ 32,90 | ≤ 32,90 | ≤ 16,45 | ≤ 8,23 |
| Mais Que Abundante, iFood | 52,90 × 0,70 − 20,00 = 37,03 − 20,00 | ≈ 17,03 | ≤ 17,03 | ≤ 8,52 | ≤ 4,26 |
| Pão Nosso, próprio (pior caso) | 25,90 − 20,00 | ≥ 5,90 | ≥ 5,90 | ≥ 2,95 | ≥ 1,48 |
| Pão Nosso, iFood (pior caso) | 25,90 × 0,70 − 20,00 = 18,13 − 20,00 | ≥ −1,87 | 0 (não adquirir) | 0 | 0 |

Os valores de f = 0,5 e 0,25 são só sensibilidade. **f é decisão do dono (D2)**, não recomendação do PGI.

**Leitura:**
- **CPP_max_próprio (f = 1), por pedido de um lanche:** entre ~R$ 5,90 e R$ 32,90, menos (E − F), Emb e tp. Esse é o teto dos especialistas de mídia, porque o destino da mídia é o canal próprio.
- **CPP_max_iFood:** entre 0 e ~R$ 17,03, menos Emb. Nenhuma mídia própria leva ao iFood (R11, R21).
- **Vantagem do canal próprio por pedido:** M_próprio − M_iFood = 0,30 × P + F − E − tp(P + F) (com E_loja = 0 no iFood e a mesma Emb). No Mais Que Abundante, 15,87 + F − E − tp(52,90 + F). Se E > F, a vantagem encolhe.

**Verba atual frente à margem (ESTIMADO):**
- A relação R$ 600 ÷ 30 = **R$ 20** não é CPP. Se só uma fração a dos 30 pedidos vier da mídia, CPP = 20 ÷ a. <!-- Orquestrador, E7: exemplo com entrada arbitrária removido (ajuste 7 da auditoria, mesmo critério do G4). -->
- **Pedidos que a verba atual precisa gerar só para empatar (f = 1):** 600 ÷ M_próprio. Com M = 32,90: ≈ 18,2 pedidos/mês, ou seja, ≥ 61% dos 30 (18,2 ÷ 30). Com M = 5,90: ≈ 101,7 pedidos/mês, acima de todo o delivery atual.
- Com f ≤ 0,5, mesmo a leitura mais otimista (todos os 30 vindos da mídia, todos de Mais Que Abundante) dá R$ 20 > R$ 16,45, ou seja, **acima do teto**. A verba atual pode estar dentro ou fora do CPP_max. **Só VA2 decide.**

### Artefato 4. Meta 5 × B: decomposição, capacidade e trajetória
**Definição**
- B = B_W + d × I, em que B_W = pedidos de delivery confirmados por WhatsApp/site, I = pedidos confirmados no iFood e d = 1 se D6 = sim (0 se não).
- Meta T = 5 × B; distância G = T − B = 4 × B.
- Com B = B_W = 30 (`HIPÓTESE` "por mês"): **T = 150/mês, G = +120** (`ESTIMADO`: 5 × 30; 4 × 30). Com o iFood: T = 5 × (30 + I).
- Ritmo implícito: +120 ÷ 30 dias ≈ **+4 pedidos/dia** se a loja abrir todos os dias. Com d_abertos dias: 120 ÷ d_abertos (S3).
- **Só contam pedidos com M > 0** (R24).

**Por canal e por origem (canal próprio):**
- P_próprio = Σ_o (Conversas_o × c_o) + Recorrentes.
- o ∈ {Q-2 balcão, Q-1 embalagem, P Perfil, S orgânico/site, M Meta, G Google, B base, sem código/declarado}.
- c_o = conversão conversa → pedido confirmado da origem o.
- Recorrentes = clientes próprios ativos × frequência (base com consentimento).
- ΔP_próprio = Σ_o ΔConversas_o × c_o + Σ_o Conversas_o × Δc_o. O primeiro termo é demanda (H7, H4, H6); o segundo é conversão (H1, H2).
- **Limite da conversão sozinha:** chegar a 5B só por conversão exigiria c × 5 com as mesmas conversas. Por isso a maior parte de G precisa vir de **novas conversas** (balcão, Perfil, mídia) (`HIPÓTESE`, a confirmar com a planilha).
- **Limite da mídia com a verba atual:** pedidos_mídia = 600 ÷ CPP. Para a mídia cobrir G = 120 sozinha, seriam necessários **CPP ≤ R$ 5,00** (600 ÷ 120) além dos pedidos que já gera. Para cobrir os 150 inteiros, CPP ≤ R$ 4,00 (600 ÷ 150). A mídia complementa; não carrega a meta com a verba atual. Mais verba é **decisão do dono (D8)**, com teto em fórmula: Verba ≤ min(V_autorizada; CPP_max_próprio × N_capacidade).

**Checagem escala × capacidade:**
| Componente | Dado | Conta (ESTIMADO) | Conclusão |
|---|---|---|---|
| Cozinha | 100 pedidos/h · `DECLARADO` | T = 150/mês ≈ 5/dia (150 ÷ 30); mesmo concentrados numa hora, 5 ≪ 100 | Não limita, mesmo que a real seja 10% da declarada; **mas a cozinha também atende o balcão** (volume S1) |
| Capacidade ociosa por janela | — | C_ociosa_j = min(cozinha livre, entregas livres, atendimento livre) na janela j, descontando o balcão e o delivery atuais | Sem S1/S3, não calculável |
| Entregadores | sem dado (S3) | n_entregadores_j ≥ pedidos_delivery_j/h × tempo de ida e volta (h) ÷ pedidos por viagem | **Pode limitar antes da cozinha** |
| Atendimento | 1 atendente (HIPÓTESE) | carga_j = conversas_j/h × minutos por conversa ÷ 60 ≤ fração da hora livre do balcão | **Limite provável no pico** (HA) |
| Regra | — | Pedidos incrementais por janela ≤ C_ociosa_j; nenhuma mídia nem retomada em janela sem folga | R6 |

**Trajetória (HIPÓTESE, linear a partir do B medido; revisar com os dados):**
| Marco | Alvo | Com B = 30 (ESTIMADO) | Ações que devem estar rodando |
|---|---|---|---|
| Semanas 0–2 | B medido (registro + balcão) | — | Registro, área publicada, material no balcão, auditoria S5, WhatsApp Business |
| Fim do mês 1 | ≥ 2,33 × B (B × (1 + 4/3)) | ≥ 70 | Perfil, horário e taxa (S2, S3), cardápio (S4), consentimento novo |
| Fim do mês 2 | ≥ 3,67 × B; **checkpoint mínimo 2,5 × B** | ≥ 110 (mínimo 75) | VA concluído; D7 decidida; combos em teste se D5 |
| Fim do mês 3 | 5 × B | 150 | D8 avaliada pelo dono, se CPP ≤ CPP_max e houver capacidade |

O mês 1 inclui a medição, então o alvo de 2,33B é otimista. Se o mês 2 fechar abaixo de 2,5B, o orquestrador leva ao dono a escolha entre estender o prazo e avaliar verba condicionada (D8). O PGI não "força" a meta com promoção.

### Artefato 5. Estratégia local (6 bairros)
**Área**
- [ ] Área de entrega = **Vila Itaim, Jardim Romano, Vila Nova Itaim, Vila Seabra, Jardim Silva Teles, Vila Aymoré** (`DECLARADO`). Nenhuma mídia fora dela.
- [ ] Orquestrador: localizar os 6 no mapa. Vila Seabra não foi localizada; Vila Aymoré tem variações de grafia (Aimoré/Aimore). Fontes acima (PÚBLICO, inconclusivo).
- [ ] Meta: pino no endereço com raio **inscrito** na área dos 6 bairros (nunca um raio que passe da área) ou pinos por bairro.
- [ ] Google: local por raio ou pinos, opção "Presença".
- [ ] Publicar a lista dos 6 bairros já; taxa por bairro após S2.

**Homônimo (regra da rodada 0, mantida e ampliada)**
- [ ] "Itaim" sozinho nunca é critério de local nem palavra-chave. Negativas do bloco I (Itaim Bibi, Faria Lima, Vila Olímpia etc.).
- [ ] Termos protegidos (nunca negativar): itaim, vila itaim, itaim paulista e, novo, **vila nova itaim**.
- [ ] Antes de usar qualquer outro bairro como termo de pesquisa, checar homônimos em outras regiões (`HIPÓTESE` de risco, não verificada).
- [ ] Textos sempre com "Vila Itaim, Zona Leste".

**Horário:** publicar após S3. Veiculação e mensagens só nesse horário. Nas janelas sem folga (pico do balcão), nada de mídia nem de retomada.

**Busca e mapas:** Business Profile completo (ENT-04 rodada 0, Art. 1), com área de serviço = 6 bairros, cardápio com os preços do site, link para o site ou WhatsApp com `Ref P-1`.

**Prova social:** pedido de avaliação a **todos** os pedidos entregues do canal próprio, sem incentivo e sem filtro (99-plano, política 7400114). A seção "em breve" do site só volta com avaliações reais.

**Balcão (novo)**
- [ ] Material com QR (cardápio do site), WhatsApp, 6 bairros, horário.
- [ ] Convite verbal no caixa para salvar o número, com consentimento registrado e separado.
- [ ] Sem desconto nem brinde.

**Consistência:** mesmo nome (D3), @entreirmaosburguers.oficial, telefone, horário, área e cardápio em todos os canais; preços do iFood conforme D4.

### Artefato 6. Portões e padrão de código
**Verba atual (novos; condições do G1):**
| Portão | Condição | Origem |
|---|---|---|
| VA1 | Auditoria da configuração (S5): objetivo, destino, geografia nos 6 bairros, horário, públicos (sem religião), termos de pesquisa (Itaim Bibi), preço mostrado | DECLARADO (exportações) |
| VA2 | Todo anúncio ativo com `Ref` (M-…/G-…) e registro de pedido confirmado rodando ≥ 2 semanas (`HIPÓTESE`) | CONFIRMADO (caixa) + RASTREADO (código) |
| VA3 | CPP observado × CPP_max_próprio com N ≥ N_min. Dentro de CPP_max × (1 ± 1/√N) é inconclusivo (99-plano) | ESTIMADO |
| VA4 | Recomendação E3/E4 apresentada; **decisão do dono registrada (D7)** | aprovação escrita |

**Verba nova:** V1–V6 da ENT-02 Art. 6, mantidos. V3 e V5 agora usam a faixa do Art. 3. Aumento só com D8.

**Teto de verba (fórmula, sem valor):** Verba_mês ≤ min(V_autorizada pelo dono; CPP_max_próprio × Σ_j C_ociosa_j no mês). Antes de S2, S3 e D2, esse teto não é calculável.

**Código (proposta a validar pelo orquestrador; tracking sem especialista ativo):** dentro do padrão `Ref: {ORIGEM}-{PEÇA}`, `Q-1` = cartão na embalagem do delivery; `Q-2` = material do balcão. Os demais códigos seguem o 99-plano.

### Artefato 7. Metas por etapa
| Etapa | Meta | Fórmula | Origem dos dados | Prazo (HIPÓTESE) |
|---|---|---|---|---|
| Mensuração | 100% dos pedidos de delivery com canal, valor, bairro e `Ref`/origem; balcão diário | registrados ÷ caixa | CONFIRMADO | semana 0–1 |
| Linha de base | B, ticket_c, conversas, % só área/horário, balcão | por canal, mesmos dias | CONFIRMADO + contagem | semana 2 |
| Balcão → delivery | Pedidos `Q-2` > 0 e crescendo, sem queda do balcão | Σ pedidos `Q-2`; balcão(t) ≥ balcão(base) | CONFIRMADO | 4 semanas |
| Descoberta → conversa | Conversas novas por origem acima da base | Σ_o Conversas_o | contagem agregada | 4 semanas |
| Conversa → pedido | c acima da base; % só área/horário abaixo | pedidos ÷ conversas | CONFIRMADO ÷ contagem | 2 semanas após publicar |
| Verba atual | CPP_M, CPP_G ≤ CPP_max_próprio | investimento ÷ pedidos com `Ref`, separando rastreado, declarado e estimado | CONFIRMADO + RASTREADO | após VA2 |
| Margem | M_c > 0 em todo canal; ≥ mínimo D2 | Art. 3 | DECLARADO (S2) | após S2 |
| Volume | P_delivery = 5 × B | Art. 4 | CONFIRMADO | 3 meses |
| Freio | Pedidos totais e margem total ≥ base | Σ_c P_c × M_c | CONFIRMADO | contínuo |
| Recompra | Recompra própria acima da base | clientes próprios com 2+ ÷ clientes próprios | CONFIRMADO (consentimento) | 8 semanas |

### Artefato 8. Restrições revisadas para os especialistas
1. **R1 (mantida).** Pedido só conta quando confirmado pelo caixa (D1). Conversa, clique, carrinho ou "pedido enviado" nunca são pedido.
2. **R2 (revisada).** Verba **nova**: bloqueada até V1–V6 e D8. Verba **atual** (R$ 600/mês): avaliada por VA1–VA4. Toda recomendação sobre ela vai ao dono (D7). O PGI não muda orçamento.
3. **R3 (revisada).** Nenhum valor novo de verba em reais. CPP_max só pela fórmula e faixa do Art. 3; f = D2.
4. **R4 (revisada).** Freio duplo: pausar ou revisar se os pedidos totais da loja (balcão + delivery) ou a margem total caírem abaixo da base nos mesmos dias, mesmo com o delivery subindo.
5. **R5 (mantida).** Veiculação e mensagens só no horário de funcionamento (S3). Até lá, a E3/E4 verifica o horário configurado hoje.
6. **R6 (revisada).** Nenhuma mídia nem retomada em janela sem C_ociosa_j > 0, com C_ociosa = min(cozinha, entregas, atendimento), descontando o balcão.
7. **R7 (revisada).** Geografia só nos 6 bairros declarados, por raio inscrito ou pinos. Nunca raio genérico.
8. **R8 (mantida e ampliada).** "Itaim" sozinho nunca é local nem palavra-chave; negativas do bloco I; termos protegidos itaim, vila itaim, itaim paulista e vila nova itaim; checar homônimos dos outros bairros antes de usá-los como termo.
9. **R9 (mantida).** Business Profile completo antes de ampliar ou otimizar a pesquisa paga.
10. **R10 (revisada).** Ofertas autorizadas = os 10 hambúrgueres com os preços do site (`PÚBLICO`; "os mesmos do site" · `DECLARADO`). Preço em anúncio só se o dono confirmar que está vigente. **Nenhum desconto, cupom, frete grátis, combo ou preço novo foi autorizado**; combos só como proposta após S2, S4 e D5. Nada de urgência ou escassez falsas.
11. **R11 (revisada).** O destino da mídia é o canal próprio (WhatsApp/site). Nenhuma mídia paga para a loja do iFood.
12. **R12 (revisada).** Consentimento declarado sem prova vale como **sem consentimento** para envio. Nada promocional, e nenhum disparo à base antiga (nem pedido de consentimento), até S7 e validação da base legal. Consentimento novo só registrado e separado do pedido.
13. **R13 (mantida).** Proibido segmentar por religião ou crença.
14. **R14 (mantida).** Nunca usar dados de clientes do iFood. Material no pedido do iFood só após verificar os termos.
15. **R15 (revisada).** Instagram oficial: @entreirmaosburguers.oficial (`DECLARADO`). Grafia do nome pendente (D3).
16. **R16 (revisada).** Métrica que decide: custo por pedido confirmado e margem por pedido por canal. ROAS, alcance, CTR e conversas são apoio. A relação R$ 20 (600 ÷ 30) não é CPP.
17. **R17 (mantida).** Atribuição separa rastreado (`Ref`), declarado e estimado.
18. **R18 (mantida).** Dados pessoais só em `data/imports/` e `data/processed/`; relatórios agregados.
19. **R19 (mantida).** Nível máximo: recomendar ou preparar como documento.
20. **R20 (nova).** Chatbot e automações fora do escopo. Só recursos do app WhatsApp Business. Nenhuma ferramenta escolhida.
21. **R21 (nova).** iFood: nenhum cupom, promoção ou anúncio pago até M_iFood > 0 por item (S2, S10). Não levar ao iFood o cliente do canal próprio.
22. **R22 (nova).** Balcão → delivery só por convite e conveniência, sem incentivo de preço. Mirar ocasiões novas e medir canibalização (R4).
23. **R23 (nova).** O que depender de tracking ou copy (Fase 2) ou de financeiro (Fase 3) é marcado "sem especialista ativo".
24. **R24 (nova).** A contribuição de cada especialista para 5 × B é reportada em pedidos confirmados com M > 0, por fórmula. Nunca em conversas.
25. **R25 (nova).** Toda recomendação de aumento de verba sai rotulada **"DECISÃO DO DONO"**, condicionada a VA1–VA4 e V1–V6, com teto em fórmula (Art. 6).

### Artefato 9. Briefings

#### Briefing E3: meta-ads-specialist (PED-13)
- **Pergunta:** o que verificar e recomendar ao dono sobre os R$ 450/mês atuais, e que configuração mede pedido de delivery confirmado nos 6 bairros com CPP ≤ CPP_max_próprio?
- **Contexto:** ENT-11, esta ENT-12 e ENT-03 da rodada 0 (base). O pedido fecha no WhatsApp; o resultado só existe com `Ref M-…` registrado no caixa. Não há exportação ainda (S5). O balcão é a maior base de clientes. O teto é CPP_max_próprio entre ~5,90 e ≤ 32,90 por pedido de 1 lanche (f = 1), antes de Emb, E e tp. A verba atual só empata se gerar ≥ 600 ÷ M_próprio pedidos (Art. 3).
- **Restrições:** R1–R8, R10–R13, R15–R19, R20, R22–R25.
- **O que entregar:**
  - (a) Checklist VA1 para a exportação S5: objetivo, destino, geografia (6 bairros, nada de Itaim Bibi), horário, públicos (sem religião; listas só com consentimento), criativos e preços mostrados, pixel/evento.
  - (b) Sem S5: o checklist e a lista de prints a pedir ao dono.
  - (c) Regra de decisão sobre a verba atual (manter, corrigir configuração ou pausar parte) por CPP × CPP_max com N_min e faixa inconclusiva, como **recomendação ao dono (D7)**.
  - (d) Como marcar cada anúncio com `Ref M-{PEÇA}`.
  - (e) Reconfiguração dentro do valor atual, se a auditoria indicar.
  - (f) Ângulos com prova real e sem oferta: produto, vizinhança Zona Leste, "entregamos em [6 bairros]", e "já conhece do balcão? peça em casa" (copy sem especialista ativo; sem texto final).
  - (g) Condições para aumento só como fórmula, rotuladas "DECISÃO DO DONO".
- **Métrica que decide:** custo por pedido confirmado ≤ CPP_max_próprio; M_próprio − CPP > 0.
- **Fora do escopo:** valores novos em reais; publicar ou alterar campanhas.

#### Briefing E4: google-ads-specialist (PED-14)
- **Pergunta:** qual a sequência Business Profile → avaliação dos R$ 150/mês atuais que capta demanda existente nos 6 bairros com CPP ≤ CPP_max_próprio, sem desperdício no Itaim Bibi?
- **Contexto:** ENT-04 da rodada 0 (base). Perfil não verificado. Área agora conhecida. "Vila Nova Itaim" também contém "Itaim". Com R$ 150/mês, o N de pedidos será pequeno: a leitura por 1/√N vale.
- **Restrições:** R1–R3, R5–R10, R16, R17, R19, R23–R25. Prioridade obrigatória: R9.
- **O que entregar:**
  - (a) Checklist do Perfil com área de serviço = 6 bairros e `Ref P-1`.
  - (b) Checklist VA1 para a conta: tipo de campanha (se for PMax ou campanha inteligente, avaliar e recomendar ao dono), geografia "Presença", relatório de termos de pesquisa (Itaim Bibi), negativas do bloco I e termos protegidos (incluindo vila nova itaim), conversões configuradas.
  - (c) Regra de decisão manter/corrigir/pausar como recomendação ao dono (D7).
  - (d) `Ref G-{PEÇA}` e como o pedido confirmado vira conversão (tracking sem especialista ativo).
  - (e) Termos de bairro só depois da checagem de homônimos.
  - (f) Aumento só em fórmula, rotulado "DECISÃO DO DONO".
- **Métrica que decide:** custo por pedido confirmado ≤ CPP_max_próprio. Pedidos com origem Google/Maps (`P`) são apoio.
- **Fora do escopo:** lista final de palavras-chave, lances, valores em reais.

#### Briefing E5: followup-specialist (PED-15)
- **Pergunta:** que fluxos levam o cliente do balcão ao delivery com consentimento (H7), aumentam a conversão de conversa em pedido no mesmo turno e preparam a recompra só com consentimento demonstrável, sem sobrecarregar a única atendente?
- **Contexto:** ENT-05 da rodada 0 (base: S0–S7, bases legais pretendidas). Uma atendente responde a maior parte (HIPÓTESE) e pode atender o balcão no pico. A área já é conhecida (6 bairros); taxa e horário pendentes (S2, S3). A base antiga tem consentimento sem prova. O dono quer chatbot (fora do escopo).
- **Restrições:** R1, R5, R6, R10, R12, R14, R18–R20, R22–R24. Tracking e copy **sem especialista ativo**.
- **O que entregar:**
  - (a) Fluxo balcão → delivery: convite no caixa, registro de consentimento separado da compra, material `Q-2`, sem incentivo.
  - (b) Primeira resposta com os 6 bairros já, e campos de taxa e horário a preencher.
  - (c) Retomadas S1–S4 no mesmo turno, com limite de toques e suspensas em janela sem folga de atendimento.
  - (d) "Como nos conheceu" e o momento de registrar `Ref`/origem.
  - (e) Pós-entrega a todos os pedidos do canal próprio, sem filtro.
  - (f) Base antiga: nenhuma mensagem até S7 e validação da base legal.
  - (g) Recompra e inativos só como estrutura, sem texto promocional final.
  - (h) Carga estimada por pedido em minutos de atendimento, como fórmula, para a checagem de capacidade.
- **Métrica que decide:** conversão conversa → pedido confirmado; pedidos de delivery com origem balcão (`Q-2`); consentimentos registrados. A mediana da 1ª resposta é apoio.
- **Fora do escopo:** envio de mensagens; escolha de ferramenta de chatbot; textos promocionais antes de S7.

---
**Fontes públicas consultadas nesta entrega (2026-12-12):**
- [Site Entre Irmãos, cardápio](https://entreirmaosburguer.com.br/)
- [Serasa: abrir loja no iFood](https://www.serasa.com.br/blog/abrir-loja-no-ifood/) (secundária)
- [Plusdin: vender no iFood](https://plusdin.com.br/vender-no-ifood/) (secundária)
- [Remessa Online: como vender no iFood](https://www.remessaonline.com.br/blog/como-vender-no-ifood/) (secundária)
- [Bling: como precificar no iFood, fev/2026](https://blog.bling.com.br/como-precificar-no-ifood/) (secundária)
- [Prefeitura de SP, Gestão Urbana, PA-MP](https://gestaourbana.prefeitura.sp.gov.br/wp-content/uploads/2018/02/PA-MP.pdf)
- [QuintoAndar: Extremo Leste de SP](https://www.quintoandar.com.br/guias/?p=495162)
- [Zap Imóveis: guia de bairros de São Paulo](https://www.zapimoveis.com.br/guia-de-bairros/sp+sao-paulo/)

---

## Validação do orquestrador (antes do G2)
**Contas conferidas** (todas batem): 600 ÷ 120 = 5,00; 600 ÷ 150 = 4,00; 20 ÷ 0,70 = 28,57; 52,90 × 0,70 − 20 = 17,03; 25,90 × 0,70 − 20 = −1,87; 600 ÷ 32,90 ≈ 18,2 (≈ 61% de 30); 600 ÷ 5,90 ≈ 101,7; sensibilidade em f (16,45 / 8,23 / 8,52 / 4,26 / 2,95 / 1,48); trajetória com B = 30 (70 / 110 / mínimo 75 / 150).

**Critérios do bloco D cobertos por esta entrega:** custo por pedido máximo a partir da margem informada (Art. 3); volume × capacidade informada (Art. 4); segmentação na área informada (Art. 5, R7); margem por pedido, não ROAS (Art. 2–3, R16); só ofertas autorizadas (R10). O gargalo confirmado ou refutado está na ENT-11.

**Checagem cruzada:**
| Verificação | Resultado |
|---|---|
| Escala × capacidade | Ok: meta ≈ 5 pedidos/dia contra 100/h declarados; entregadores e atendimento abertos (R6) |
| ROAS × margem | Ok: decisão por CPP ≤ M × f; ROAS só apoio |
| Oferta × autorização | Ok: nenhum desconto, combo ou preço novo (R10) |
| Rastreado × confirmado | Ok: R1, R16, R17; a relação R$ 20 não é CPP |
| Comunicação × consentimento | Ok: base antiga bloqueada, inclusive para pedir consentimento (R12) |
| Verba atual × condições do G1 | Ok: recomendação 2 e D7/D8/R25 seguem as condições. **Ponto para o G2:** "manter o nível declarado enquanto VA1–VA4 rodam" é uma recomendação ao dono, não decisão do PGI |

**Ressalvas para registrar no G2 (não bloqueiam):**
1. **Planos do iFood (12%/23%, mensalidade):** vêm de fontes secundárias, não oficiais. Servem só para levantar a `HIPÓTESE` de que os 30% incluem entrega e pagamento. Não entram em nenhuma conta nem recomendação até S2 ou o contrato. A "mensalidade fixa" fica como `HIPÓTESE` de custo a confirmar.
2. **Localização dos bairros:** as afirmações sobre Vila Aymoré/Aimoré e Jardim Silva Teles estão como `PÚBLICO` inconclusivo. A geografia fina continua pendência do orquestrador, antes de E3/E4 fecharem raio ou pinos.
3. **Códigos `Q-1`/`Q-2`:** são compatíveis com o padrão único da rodada 0 (`Q` = cartão/QR, `{PEÇA}` = versão). Adoto `Q-1` = embalagem do delivery e `Q-2` = balcão (tracking sem especialista ativo).
4. **Forma:** a seção 5 não tem justificativa para a recomendação 8. Ela é a mesma da ENT-02 Art. 3 da rodada 0: "combos sem margem conhecida podem reduzir a margem". Registro aqui para rastreabilidade.
5. **Trajetória mensal e checkpoint 2,5 × B:** são `HIPÓTESE` do especialista, não meta do dono. Viram meta só com aprovação do dono, depois de B medido.

**Portão G2:** aprovado por Eliasaf em 2026-12-12 nos três pontos (tese e R1–R25; manutenção da verba atual sem aumento enquanto VA1–VA4 rodam, como recomendação ao dono, D7; briefings e códigos `Q-1`/`Q-2`). Detalhe em `01-portoes.md`.
