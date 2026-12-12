---
tipo: ENTREGA
id: ENT-entre-irmaos-20261212-11
responde_a: PED-entre-irmaos-20261212-11
rodada: 1
cliente: entre-irmaos
especialista: growth-orchestrator (Skill growth-diagnosis)
status: parcial
confianca: media
nivel_de_acao: analisar
requer_aprovacao: nao
depende_de: [ENT-entre-irmaos-20261212-01]   # diagnóstico da rodada 0, ponto de partida
---

## Resumo executivo
Os dados do dono mudam o retrato da rodada 0. **O delivery é pequeno e o balcão é o maior canal.** O WhatsApp tem uns 30 pedidos, provavelmente por mês, e o iFood está no 1º mês. A cozinha declara até 100 pedidos/hora. Com isso, **duas hipóteses caem:** a dependência do iFood (H5) e a capacidade da cozinha como limite (provisoriamente). O **gargalo principal provável é demanda de delivery:** poucos pedidos chegam e se convertem no delivery. Isso acontece mesmo com R$ 600/mês já investidos em Meta e Google, sem nenhuma medição de pedido. A etapa exata (descoberta ou conversão) continua ponto cego. Prioridades para a estratégia: **(H6)** medir e auditar a verba que já roda antes de qualquer verba nova; **(H1)** tirar a fricção do canal próprio, já que a área agora é conhecida mas continua fora do site; **(H7)** levar ao delivery os clientes do balcão, que é o maior grupo de clientes. Nada disso exige verba adicional. A margem só sai como fórmula e faixa. No lanche mais caro, o pedido próprio deixa no máximo R$ 32,90 antes de embalagem, entrega e taxa, e o iFood cerca de R$ 17,03 se o preço for igual.

## 1. Contexto
- **Pergunta (PED-11):** onde está o maior limitador de pedidos confirmados com margem; se o gargalo da rodada 0 se confirma; o que limita a meta 5x delivery.
- **Objetivo de negócio:** pedidos de delivery = 5 × linha de base · `DECLARADO` · dono, via Eliasaf, 2026-12-12 (resposta 12). Prazo de 3 meses vindo da pergunta, `HIPÓTESE`.
- **Métrica de negócio:** pedidos de delivery **confirmados** por mês e por canal (WhatsApp/site e iFood), contados no caixa. Métrica de controle: margem por pedido por canal. A definição de "confirmado" (pago ou entregue, D1) continua aberta.
- **Período:** último mês, só com números declarados de forma aproximada. Sem registro de pedidos nem exportação de mídia.
- **Restrições:** capacidade declarada alta, ainda não confirmada por componente; capacidade financeira desconhecida (só o gasto atual de R$ 600/mês); consentimento da base sem prova.

## 2. Diagnóstico

### Funil do período (delivery)
| Etapa | Volume | Origem | Taxa para a próxima | Custo por etapa | Situação |
|---|---|---|---|---|---|
| Investimento em mídia | R$ 600/mês (Meta 450 + Google 150) | DECLARADO (soma ESTIMADO) | — | — | Com dado (declarado) |
| Descoberta (Meta, Google, iFood, Maps, Instagram, balcão) | sem dado | — | sem dado | sem dado | Ponto cego |
| Visita ao site / conversa iniciada no WhatsApp | sem dado | — | sem dado | sem dado | Ponto cego · fricção pública: horário, área e taxa só por conversa |
| Cardápio visto / itens no carrinho | sem dado | — | sem dado | — | Ponto cego · fricção pública: só hambúrgueres têm itens |
| Pedido de delivery confirmado: WhatsApp/site | ~30/mês | DECLARADO. Por esclarecimento do dono (via Eliasaf, 2026-12-12), são os mesmos ~30 pedidos de entrega nos 6 bairros. "Por mês" continua HIPÓTESE (S1) | — | Ver "relação mídia ÷ pedidos" abaixo | Com dado aproximado |
| Pedido de delivery confirmado: iFood | sem dado (1º mês) | — | — | Comissão de 30% (DECLARADO) | Ponto cego |
| Entregue | sem dado | — | sem dado | Custo de entrega PENDENTE | Ponto cego |
| Recompra | sem dado | — | — | — | Ponto cego · contatos guardados; consentimento sem prova |
| *Fora do delivery: balcão* | "a maior parte" dos pedidos | DECLARADO | — | — | Com dado qualitativo |

**Relação mídia ÷ pedidos do WhatsApp** (`ESTIMADO`, não é custo por pedido): R$ 600 ÷ ~30 = **R$ 20 por pedido de WhatsApp**. Leitura: se todos os ~30 pedidos viessem da mídia, cada um teria custado R$ 20. Como parte vem de outras origens (indicação, balcão, orgânico), o custo real por pedido gerado pela mídia seria **maior** que R$ 20. Isso vale a menos que a mídia também gere pedidos de balcão ou de iFood, e hoje ninguém sabe se gera. Para comparar: no lanche mais caro, a margem do canal próprio é de no máximo R$ 32,90, antes de embalagem, entrega e taxa (abaixo). A relação sugere, como `HIPÓTESE`, que a mídia atual pode estar consumindo boa parte da margem dos pedidos que gera. Só as exportações (S5) e o registro de origem resolvem isso.

### Mensuração
**Não confiável.** Não há ticket médio ("ainda não tenho"), o que indica que não existe registro de pedidos com valor (`HIPÓTESE`). Os volumes são declarações aproximadas, e R$ 600/mês rodam sem medição conhecida de pedido confirmado (`TRACKING.md`). Pela regra da Skill, mensuração vem antes de qualquer conclusão de performance. **Mudança em relação à rodada 0:** lá a regra era "nenhuma verba antes de medir". Agora a verba **já existe**, então o problema de mensuração passa a ter custo mensal conhecido. Esta entrega **não recomenda mudar orçamento**: essa decisão é dos especialistas de mídia (E3/E4) e do dono. O ponto vai para o portão G1 (abaixo).

### Capacidade
- Declarada: até 100 pedidos/hora (`DECLARADO`). Demanda de delivery observada: ~30/mês (`HIPÓTESE`). Meta: ~150/mês se a base for só o WhatsApp (5 × 30, `ESTIMADO`).
- **Conclusão:** a cozinha não é o limite da meta, mesmo que a capacidade real seja uma fração da declarada. Gargalo de capacidade da cozinha está **refutado provisoriamente**.
- **Ainda aberto:** entregadores (quantos, próprios ou terceiros), atendimento (uma atendente responde a maior parte, `HIPÓTESE`, e não se sabe se ela também atende o balcão no pico), dias e horários (S3). Se a mesma pessoa atende o balcão e o WhatsApp no pico, o atendimento pode limitar antes da cozinha (`HIPÓTESE`).

### Margem por pedido (fórmula e faixa; financeiro sem especialista ativo)
M_pedido = preço dos itens + taxa de entrega cobrada − CMV − comissão − custo de entrega − embalagem − taxa de pagamento (`niches/hamburgueria/kpis.md`).

| Caso | Conta | Antes de embalagem, entrega e taxa | Origem |
|---|---|---|---|
| 1 Mais Que Abundante, balcão/WhatsApp | 52,90 − 20,00 | ≤ R$ 32,90 | Preço `PÚBLICO` (site, 2026-12-12); custo `DECLARADO` (resposta 4) |
| 1 Mais Que Abundante, iFood, se o preço for igual | 52,90 × 0,70 − 20,00 | ≈ R$ 17,03 | Preço igual `HIPÓTESE` (S10); 30% `DECLARADO` |
| 1 Pão Nosso, balcão/WhatsApp, pior caso (CMV ≤ 20, `HIPÓTESE`) | 25,90 − 20,00 | ≥ R$ 5,90 | Idem |
| 1 Pão Nosso, iFood, pior caso | 25,90 × 0,70 − 20,00 | ≥ − R$ 1,87 | Idem |

**Custo por pedido máximo (para a E2):** CPP_max_canal = M_canal × f, em que f é a fração da margem que o dono aceita gastar para conseguir um pedido (decisão D2). Com f = 1 (empate), o limite no lanche mais caro fica abaixo de R$ 32,90 no canal próprio e de R$ 17,03 no iFood, já descontados embalagem, entrega e taxa, que ainda são desconhecidos. O valor fechado depende de S2 (custos) e do ticket medido.

### Hipóteses de gargalo: revisão da rodada 0 e novas, priorizadas
| Prioridade | Hipótese | Etapa | Evidência disponível | Nível | Corrige com verba? | Como confirmar |
|---|---|---|---|---|---|---|
| — | **H5. Dependência do iFood** (rodada 0) | Mix | iFood no 1º mês; balcão é a maior parte · `DECLARADO` (resposta 2) | **Refutada** | — | Já refutada. O iFood passa a ser **decisão estratégica** (canal de descoberta com margem menor, 30%) para a E2, não gargalo |
| — | **HC. Capacidade da cozinha** | Operação | 100 pedidos/h contra ~30/mês · `DECLARADO` / `HIPÓTESE` | **Refutada provisoriamente** (cozinha) | — | S3: entregadores, atendimento, dias e horários |
| **1** | **H6 (nova). Verba atual sem medição e sem direção comprovada para pedido de delivery na área:** R$ 600/mês rodam sem saber o que geram, com risco de objetivo errado (alcance ou mensagens em vez de pedido), destino errado ou geografia errada ("itaim" atrai o Itaim Bibi) | Mídia → pedido | Verba e falta de resultado conhecido · `DECLARADO` (resposta 8); falta de registro · `HIPÓTESE` (resposta 3); relação R$ 20 por pedido de WhatsApp · `ESTIMADO`; homônimo · `PÚBLICO` (rodada 0, ENT-04) | Hipótese (o fato da verba sem medição é declarado; o efeito não é medido) | **Não**: medir e auditar, sem verba nova | S5 (exportações dos últimos 30 dias, objetivo, destino, geografia) + registro de pedido com origem por 2 semanas |
| **2** | **H1. Fricção no canal próprio** (rodada 0): horário, área e taxa não publicados obrigam uma conversa antes de cada pedido. A área agora é conhecida (6 bairros), mas continua fora do site | Visita → pedido | Site sem horário, área e taxa · `PÚBLICO` (2026-12-12, conferido de novo); área · `DECLARADO` (resposta 6) | Hipótese (fricção pública; efeito não medido) | Não | Planilha de turno: conversas só sobre área/horário ÷ conversas; conversão antes e depois de publicar |
| **3** | **H7 (nova). Clientes do balcão não viram clientes de delivery:** o maior grupo de clientes não tem um caminho visível para pedir em casa (cartão, QR, cardápio, número salvo com consentimento) | Base → pedido de delivery | Balcão é a maior parte · `DECLARADO` (resposta 2). O que a loja mostra no balcão: desconhecido | Hipótese | Não | Perguntar o que o balcão mostra hoje; contar pedidos de delivery com origem declarada "já comprei no balcão" |
| **4** | **H4. Pouca visibilidade local e prova social** (rodada 0): Business Profile não verificado, nenhuma avaliação no site, homônimo "Itaim" | Descoberta | Avaliações "em breve"; homônimo · `PÚBLICO` (2026-12-12) | Hipótese | Parcialmente (Perfil e avaliações sem verba) | Leitura do Business Profile e do iFood (pendências do PGI) |
| **5** | **H3. Ticket e margem limitados pelo cardápio** (rodada 0): o site só vende o lanche. Com meta em **pedidos**, H3 perde peso no volume, mas ganha peso na margem: o ticket maior é o que paga o custo por pedido | Cardápio → itens | Abas vazias · `PÚBLICO` (2026-12-12); "os mesmos do site" · `DECLARADO` (resposta 7) | Hipótese | Não | S4 (o que existe e o preço) + ticket medido no registro |
| **6** | **H2. Atendimento** (rodada 0): tempo de resposta e retomada. Uma atendente responde a maior parte; o desejo de um chatbot **não** é evidência de lentidão | Conversa → pedido | `HIPÓTESE` (resposta 10) | Ponto cego | Não | S9 + mediana do tempo até a 1ª resposta (amostra agregada) |

**Gargalo principal:** demanda de delivery, ou seja, poucos pedidos de delivery chegando e convertendo, em vez de capacidade ou iFood · evidência: **provável** (dados `DECLARADO`, com a unidade "por mês" como `HIPÓTESE`; nenhum registro comercial). **Por que:** a capacidade declarada supera em muito a demanda observada, o iFood é novo e o balcão mostra que o produto vende presencialmente. A distância até a meta (+120 pedidos/mês, se a base for 30) só se explica por falta de pedidos de delivery, não por falta de operação. **Dentro do funil, a etapa exata é ponto cego:** não se sabe se faltam conversas (descoberta, H6/H4/H7) ou se as conversas não viram pedido (conversão, H1/H2). A planilha de turno separa as duas coisas em 1 a 2 semanas.

**Gargalos secundários:** H1, H7. **Pontos cegos:** todas as etapas entre descoberta e pedido; resultado da mídia; ticket; margem real; recompra.
**Escala:** bloqueada para verba **nova** (margem e ticket desconhecidos). A verba atual tem tratamento próprio (G1, decisão 2).

**Resultado frente à rodada 0:** H1 continua prioritária, mas como gargalo **secundário** dentro de um gargalo maior, que é a demanda de delivery. H3 cai de 2ª para 5ª (a meta é volume). H5 está refutada. Entram H6 e H7.

## 3. Dados utilizados
| Dado | Valor | Origem | Fonte | Período |
|---|---|---|---|---|
| Canal principal | Balcão, "a maior parte" | DECLARADO | Dono, via Eliasaf, 2026-12-12 (resposta 2) | atual |
| Pedidos pelo WhatsApp | ~30 (por mês: HIPÓTESE) | DECLARADO / HIPÓTESE | Idem (resposta 2) | último mês (HIPÓTESE) |
| iFood | 1º mês, sem volume | DECLARADO | Idem (resposta 2) | atual |
| Ticket médio | Desconhecido | DECLARADO | Idem (resposta 3) | — |
| Comissão iFood | 30% | DECLARADO | Idem (resposta 4) | atual |
| Custo do maior lanche | R$ 20,00 | DECLARADO | Idem (resposta 4) | atual |
| Preço do Mais Que Abundante / Pão Nosso | R$ 52,90 / R$ 25,90 | PÚBLICO | Site, cardápio, 2026-12-12 | — |
| Capacidade | Até 100 pedidos/hora | DECLARADO | Idem (resposta 5) | — |
| Área de entrega | 6 bairros | DECLARADO | Idem (resposta 6) | — |
| Pedidos de entrega nos 6 bairros | Os mesmos ~30 do WhatsApp ("(30)" = pedidos, não taxa); taxa de entrega por faixa sem dado | DECLARADO | Esclarecimento do dono, via Eliasaf, 2026-12-12 | último mês (HIPÓTESE) |
| Mídia atual | Meta R$ 450/mês; Google R$ 150/mês | DECLARADO | Idem (resposta 8) | mensal |
| Atendimento | Uma atendente responde a maior parte | DECLARADO / HIPÓTESE | Idem (resposta 10) | — |
| Base e consentimento | Contatos guardados; autorização sem prova | DECLARADO | Idem (resposta 11) | — |
| Meta | 5x pedidos de delivery | DECLARADO | Idem (resposta 12) | 3 meses (HIPÓTESE) |
| Site | Só hambúrgueres com itens; sem horário, área, taxa e pagamento | PÚBLICO | Site, 2026-12-12 (rodada 1) | — |
| Relação mídia ÷ pedidos WhatsApp | R$ 20 | ESTIMADO | 600 ÷ 30 | mensal |
| Meta em número, se a base for o WhatsApp | 150/mês (+120) | ESTIMADO | 5 × 30 | 3 meses |

## 4. Recomendações
| # | Recomendação | Plano de execução | Recursos | Nível de ação | Requer aprovação? |
|---|---|---|---|---|---|
| 1 | Começar já o registro de pedido confirmado por canal, com valor, bairro e origem (padrão único de código da rodada 0), para que a verba atual comece a ser medida | Rodada 0, ações 1 e 2 (registro e planilha de turno), sem mudança. Tracking **sem especialista ativo**, análise parcial do orquestrador | Equipe da loja, por turno | analisar | não nesta etapa (a execução depende do dono) |
| 2 | Levar à estratégia (PED-12) o gargalo "demanda de delivery" com H6, H1 e H7 como alavancas sem verba nova, o iFood como decisão de canal com margem menor e a meta como fórmula 5 × B | PED-12 com ENT-11 | — | analisar | não |
| 3 | Pedir ao dono as exportações da mídia atual (S5) para os especialistas de Meta e Google avaliarem os R$ 600/mês em E3/E4 | Junto com S1–S3 ou logo depois | Eliasaf, dono | analisar | não |
| 4 | Enviar ao dono S1, S2 e S3 (no máximo três por vez) | `OPEN-QUESTIONS.md` | Eliasaf | analisar | não |
| 5 | Usar a área declarada (6 bairros) como **única** área de segmentação nos planos de mídia, com a regra do homônimo Itaim Bibi mantida | Restrição para PED-12/13/14 | — | analisar | não |
| 6 | Pendências do PGI: ler Business Profile, Instagram oficial, iFood (preço, nota, tempo, taxa) e código do site; localizar os 6 bairros no mapa | Leitura pública, com fonte e data | Orquestrador | analisar | não |

## 5. Justificativas
| # | Por que | Dados que sustentam | Alternativa descartada e motivo |
|---|---|---|---|
| 1 | Sem registro, nem a verba atual nem a meta 5x podem ser medidas | Resposta 3; `TRACKING.md` | Esperar uma ferramenta nova: demora, e a verba continua sem medição |
| 2 | Os dados declarados descartam capacidade e iFood como gargalo; a falta é de demanda de delivery | Respostas 2, 5, 12 | Manter H1 como gargalo principal: não explica a distância até a meta |
| 3 | A verba já existe; avaliá-la vem antes de propor qualquer verba nova | Resposta 8 | Propor mais verba: viola "gargalo antes de orçamento" e "capacidade financeira" |
| 4 | São as três perguntas que mais mudam o plano (base, margem, capacidade) | Lacunas bloqueantes de `PROFILE.md` | Enviar as 12 de uma vez: menos chance de resposta completa |
| 5 | Fora da área, todo clique é desperdício | Resposta 6; `niches/hamburgueria/NICHE.md` §4 | Raio genérico ou "Itaim": atrai o Itaim Bibi |
| 6 | Fecha os pontos cegos de descoberta (H4) e o preço do iFood (S10) | Pendências da rodada 0 | — |

## 6. Hipóteses
| Hipótese | Como testar | Métrica | Duração | Critério de sucesso |
|---|---|---|---|---|
| H6 | Exportações (S5) + registro de origem dos pedidos | Pedidos confirmados com origem Meta/Google ÷ verba | 2 semanas de registro (`HIPÓTESE`) | Saber quantos pedidos a verba atual gera; custo por pedido ≤ CPP_max |
| H1 | Planilha de turno; publicar horário, área e taxa; comparar | Conversa → pedido confirmado; % de conversas só sobre área/horário | 1 semana de base + 2 semanas depois | Conversão sobe e a % cai, nos mesmos dias da semana |
| H7 | Caminho do balcão ao delivery (cartão/QR, consentimento) e pergunta de origem | Pedidos de delivery com origem "balcão" | 4 semanas | Pedidos de delivery com origem balcão acima de zero e crescendo |
| HC (entrega/atendimento) | S3 + planilha (tempo até a 1ª resposta no pico) | Mediana da 1ª resposta; atrasos | 1 semana | Nenhum limite abaixo da meta |
| H3 | Ticket medido antes e depois do cardápio completo | Ticket médio do canal próprio | 2 + 2 semanas | Ticket maior sem queda de pedidos |
| Unidade "30 por mês" | S1 | — | Resposta do dono | Confirmada ou corrigida |

## 7. Riscos
| Risco | Probabilidade | Impacto | Mitigação |
|---|---|---|---|
| "30" não ser por mês (ex.: por semana), o que muda a linha de base e a meta | média | alto | S1 antes de qualquer meta numérica; tudo como 5 × B |
| Capacidade real bem abaixo de 100/h (entregadores, atendimento) | média | alto | S3; nenhuma ação de demanda em horário sem folga confirmada |
| Verba atual seguir sem medição por mais meses | alta | médio | Registro já (rec. 1); avaliação em E3/E4 com S5 |
| Crescer via iFood com margem perto de zero em lanches baratos | média | alto | Margem por canal na E2; CMV por item (S2) |
| Base sem prova de consentimento usada para promoção | média | alto | Recompra só com registro demonstrável (S7) |
| Equipe não registrar pedidos | média | alto | Planilha mínima por turno; sem registro, nenhuma verba nova |

## 8. Indicadores
| Indicador | Tipo | Linha de base e origem | Meta | Prazo |
|---|---|---|---|---|
| Pedidos de delivery confirmados/mês por canal | negócio | WhatsApp ~30 (DECLARADO/HIPÓTESE); iFood sem dado | 5 × B (DECLARADO) | 3 meses (HIPÓTESE) |
| Margem por pedido por canal | negócio | Só faixa (ESTIMADO) | > 0 em todo canal; mínima por D2 | após S2 |
| Pedidos confirmados por origem paga ÷ verba | negócio | sem dado | ≤ CPP_max | após 2 semanas de registro |
| Ticket médio por canal | negócio | sem dado | após medir | — |
| Conversão conversa → pedido confirmado | apoio | sem dado | — | — |
| % de conversas só sobre área/horário | apoio | sem dado | queda | — |
| Mediana do tempo até a 1ª resposta | apoio | sem dado | — | — |

## 9. Próxima ação
- **O quê:** PED-12 ao marketing-strategist com o gargalo "demanda de delivery", H6/H1/H7, margem como fórmula e área declarada como restrição · **Quem:** orquestrador · **Depende de:** portão G1 · **Quando:** nesta sessão, depois da aprovação.

## Lacunas
| Dado que falta | Impacto na recomendação | Quem pode fornecer |
|---|---|---|
| S1 pedidos/mês por canal; unidade dos 30 | Linha de base da meta | Dono |
| S2 custos por pedido; taxa de entrega | Margem e CPP_max | Dono |
| S3 dias, horários, entregadores, atendentes | Capacidade real e programação | Dono |
| S5 exportações da mídia atual | Confirma ou refuta H6 | Dono |
| Ticket por canal | Margem; peso de H3 | Registro de pedidos |
| S7 prova de consentimento | Recompra | Dono |

## Dependências e conflitos
- **Tracking sem especialista ativo** (Fase 2): o registro de pedido segue a análise preliminar da rodada 0, `parcial`, `confianca: baixa`.
- **Financeiro sem especialista ativo** (Fase 3): margem e CPP_max só como fórmula e faixa.
- **Conflito novo, verba sem medição × regra "nenhuma verba antes de medir":** a regra da rodada 0 pressupunha verba zero. Decisão no G1 (decisão 2).
- **Chatbot (desejo do dono):** fora do escopo da Fase 1; a E5 trabalha com o app WhatsApp Business, como na rodada 0.

## Aprovações necessárias
- Nenhuma ação externa nesta entrega.

## Artefatos

### Funil e diagnóstico
Ver seção 2.

### Plano de investigação (rodada 1)
| Ordem | Especialista | Pergunta | Dados que precisa |
|---|---|---|---|
| 0 | tracking (sem especialista ativo → orquestrador, parcial) | Como registrar o pedido de delivery confirmado com canal, valor, bairro e origem a partir de agora, para medir a verba atual? | Padrão da rodada 0; S9 |
| 1 | marketing-strategist (PED-12) | Que estratégia leva o delivery a 5 × B em 3 meses com margem positiva por pedido em cada canal, usando primeiro alavancas sem verba (H1, H7, H4) e decidindo o papel do iFood? | ENT-11, perfil, nicho, ENT-02 da rodada 0 |
| 2a | meta-ads-specialist (PED-13) | O que verificar e decidir sobre os R$ 450/mês atuais, e que estrutura mede pedido confirmado nos 6 bairros declarados? | ENT-12; S5 (exportação Meta) |
| 2b | google-ads-specialist (PED-14) | Business Profile primeiro; o que verificar sobre os R$ 150/mês atuais; pesquisa local nos 6 bairros com negativas do Itaim Bibi | ENT-12; S5 (exportação Google) |
| 3 | followup-specialist (PED-15) | Caminho do balcão ao delivery com consentimento (H7); retomadas no mesmo turno; recompra só com consentimento provado | ENT-12, ENT-14; S7 |

## Validação do orquestrador (portão G1)
- **Decisão:** aprovado por Eliasaf em 2026-12-12 (detalhe em `01-portoes.md`).
- **Condições:** E3/E4 avaliam a verba atual (R$ 600/mês) como recomendação ao dono. Nenhuma mudança de orçamento é executada pelo PGI. Aumento de verba só condicionado à medição de pedido confirmado e marcado como decisão do dono. E2 segue com S1–S3 em aberto.
- **Correção pós-G1:** na resposta 6, "(30)" é quantidade de pedidos, os mesmos ~30 do WhatsApp (`DECLARADO`, esclarecimento do dono via Eliasaf, 2026-12-12). A leitura alternativa "taxa de R$ 30" foi descartada. A taxa de entrega por faixa continua sem dado (S2). O diagnóstico não muda.
