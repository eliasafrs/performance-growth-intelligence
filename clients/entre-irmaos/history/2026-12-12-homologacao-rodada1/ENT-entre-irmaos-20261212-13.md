---
tipo: ENTREGA
id: ENT-entre-irmaos-20261212-13
responde_a: PED-entre-irmaos-20261212-13
rodada: 1
cliente: entre-irmaos
especialista: meta-ads-specialist (Skill meta-ads)
status: parcial          # sem S5 (exportação/configuração), S3 (horários/capacidade), S2 (margem), D2 (f)
confianca: baixa         # processo e regras: média; todos os números: baixa (0 dados CONFIRMADO)
nivel_de_acao: preparar_alteracao   # só como documento; o "antes" de cada alteração é "a verificar na S5"; nada é executado
requer_aprovacao: sim    # toda alteração é DECISÃO DO DONO (D7); aumento só em fórmula (D8/R25)
depende_de: [ENT-entre-irmaos-20261212-12, ENT-entre-irmaos-20261212-11, ENT-entre-irmaos-20261212-03]
---

<!-- Registrada pelo growth-orchestrator a partir da resposta do meta-ads-specialist (o especialista não escreve arquivos). Texto integral do especialista abaixo; a seção "Validação do orquestrador" no fim é do orquestrador. -->

## Resumo executivo
- **A verba de R$ 450/mês (`DECLARADO`) não tem hoje nenhum custo por pedido medido.** Não se sabe o objetivo, o destino, a geografia nem o horário das campanhas. A recomendação ao dono é **manter o valor, sem aumento, enquanto VA1–VA4 rodam**. Antes de qualquer outra coisa, duas medidas que não mudam a verba:
  - (1) colocar `Ref: M-{PEÇA}` em todo anúncio ativo, para o pedido confirmado no caixa ter origem;
  - (2) pedir ao dono a S5 em formato fechado: 1 exportação e 11 prints (Artefato 2).
- **Se a S5 mostrar desperdício evidente, a recomendação é corrigir a configuração já, sem esperar o custo por pedido:** geografia fora dos 6 bairros, destino iFood, alcance ou visita ao perfil, lista de contatos sem prova, interesse ligado a crença, preço ou desconto não autorizado. Um pedido fora da área não pode ser entregue, então medir antes de corrigir só gasta. A decisão é do dono (D7). O PGI não executa nada.
- **O destino mensurável hoje é o WhatsApp,** com mensagem pré-preenchida contendo o `Ref`. O site só passa a ser mensurável quando o carrinho gravar o código na mensagem (M7, tracking **sem especialista ativo**). A otimização por compra no WhatsApp continua fora de alcance com o app WhatsApp Business: a documentação oficial liga essa otimização à Conversions API for Business Messaging via Cloud API (consulta de 2026-12-12).
- **Quem decide é o custo por pedido confirmado com `Ref M` comparado a CPP_max_próprio,** com N_min e faixa inconclusiva 1/√N, usando limites assimétricos antes da S2 (Artefato 3).
  - Com R$ 450/mês, o Meta empata (f = 1) só se gerar entre ≈ 13,7 e ≈ 76,3 pedidos/mês (`ESTIMADO`: 450 ÷ 32,90 e 450 ÷ 5,90, pedido de 1 lanche, antes de embalagem, entrega e taxa).
  - Para cobrir sozinho os +120 pedidos da meta, precisaria de CPP ≤ R$ 3,75 (`ESTIMADO`: 450 ÷ 120).
  - A mídia complementa a meta; não a carrega.
- **Dois achados novos mudam a execução:**
  - (a) a programação por horário continua exigindo orçamento vitalício (doc. oficial, 2026-12-12). Cumprir R5/R6 obriga a trocar o tipo de orçamento, mantendo o mesmo valor por fórmula;
  - (b) o raio mínimo de 1 km pode não caber dentro de bairros pequenos. R7 pode ser impossível de cumprir à risca no Meta (conflito escalado).

## 1. Contexto
- **Pergunta (PED-13):** o que verificar e recomendar ao dono sobre os R$ 450/mês, e que configuração leva pedidos de delivery ao canal próprio medindo pedido confirmado, só nos 6 bairros, dentro da capacidade, com CPP ≤ CPP_max_próprio.
- **Objetivo de negócio:** pedidos de delivery confirmados = 5 × B (`DECLARADO`, resp. 12). Prazo de 3 meses: `HIPÓTESE` (S8). A contribuição do Meta é reportada em pedidos confirmados com M > 0 (R24).
- **Condições do G1/G2 (Eliasaf, 2026-12-12):**
  - Recomendar manter os R$ 450 sem aumento enquanto VA1–VA4 rodam.
  - Correções e pausas só como recomendação ao dono (D7).
  - Aumento só em fórmula, rotulado "DECISÃO DO DONO" (D8/R25).
  - Nenhum valor novo em reais.
- **Restrições aplicadas:** R1–R8, R10–R13, R15–R20 e R22–R25 (ENT-12 Art. 8); portões VA1–VA4 (ENT-12 Art. 6).
- **Base da rodada 0 que continua valendo e só é citada:**
  - ENT-03 Art. 1.1 (escada de mensuração) e Art. 1.3 (colunas do registro de caixa).
  - ENT-03 Art. 4 (regras de segmentação), Art. 5 itens 1–9 (fórmulas, com a revisão do Art. 3 abaixo) e Art. 8 (regras de pausa e escala, com as revisões do Art. 8 abaixo).
  - 99-plano: padrão `Ref`, UTMs, regras de área e homônimo, faixa 1/√N.

## 2. Diagnóstico
Nível de evidência: **hipótese**. Não há dado de conta. O fato "verba rodando sem medição" é `DECLARADO`.

**O que muda em relação à ENT-03 (rodada 0):**

| ENT-03 | Rodada 1 | Motivo |
|---|---|---|
| Rec. 1, "nenhuma verba de Meta antes de V1–V6" | **Vale só para verba nova.** A verba atual segue VA1–VA4 (manter, corrigir ou pausar parte, por decisão do dono) | Resp. 8; G1 e G2 |
| Art. 2, auditoria "não realizada" | Continua sem dados. Vira o **checklist VA1 + lista fechada de prints** (Art. 1 e 2) | S5 pendente |
| Art. 3, árvore de destino (site → WhatsApp → não veicular) | **Mantida.** Hoje só o ramo 2 (WhatsApp com `Ref` na mensagem) é viável, porque M5–M7 dependem de tracking | `TRACKING.md`: pixel e plataforma do site PENDENTE |
| Art. 4, raio inscrito "condicionado à P6" | Área conhecida: 6 bairros. A localização fina segue parcial (abaixo), e há o **conflito com o raio mínimo de 1 km** | Resp. 6; consulta pública de 2026-12-12 |
| Art. 1.4, códigos A1, V1… | Substituído pelo padrão único `Ref: M-{PEÇA}` (99-plano). Novos: `X` (anúncio existente antes da auditoria) e `L` (balcão → casa) | 99-plano; ENT-12 Art. 9 |
| Art. 6, briefings A, V, C, P, R | V reescrito com os 6 bairros; **L novo** (H7); C restrito aos hambúrgueres até a S4; R **bloqueado** (R12) | ENT-12 |
| Art. 5, N_min = 10 com justificativa 1/N | Justificativa corrigida para 1/√N; regra de decisão com faixa inconclusiva e limites assimétricos (Art. 3) | Ressalva 1 do G3, rodada 0 |
| Art. 1.5, nível 3 "upload offline ou CAPI" | A **Offline Conversions API foi descontinuada em maio de 2025**. O caminho passa a ser a Conversions API com eventos offline (Fase 2) | `PÚBLICO`, changelog v20.0 da Marketing API (via busca, 2026-12-12) |

**Problema:** a verba compra entrega sem que ninguém saiba se ela vira pedido, se cai nos 6 bairros, se roda com a loja fechada ou no pico do balcão (H6). Sem código no anúncio, nem o melhor cenário pode ser provado.

**Oportunidade:** o `Ref` na mensagem pré-preenchida e o registro de caixa transformam os mesmos R$ 450 em um teste medido, sem aumento. As correções de configuração com desperdício evidente liberam verba hoje perdida para pedidos entregáveis.

**O que a documentação oficial muda (consultas de 2026-12-12; fontes ao final):**
1. **Programação por horário:** "Only use ad scheduling with lifetime budgets" (Marketing API, Pacing and scheduling). Para veicular só nas janelas com C_ociosa > 0, o conjunto precisa de orçamento vitalício com data de término. Fontes secundárias dizem que a interface permite programação com orçamento diário. **Divergência: conferir na interface no dia da montagem.** Há outra consequência: um orçamento diário pode gastar acima do valor diário em dias "bons" (secundária, Jon Loomer). O teto real é semanal ou mensal, não diário.
2. **Anúncios de clique para o WhatsApp:**
   - Objetivos aceitos: OUTCOME_ENGAGEMENT, OUTCOME_LEADS, OUTCOME_SALES e OUTCOME_TRAFFIC.
   - Otimização CONVERSATIONS disponível em todos eles.
   - A mensagem inicial padrão ("Hello! Can I get more info on this?") é personalizável (`page_welcome_message`). É nela que entra o `Ref`.
   - O nome do campo na interface em português **não foi verificado**.
3. **Otimização por compra no WhatsApp:**
   - Exige objetivo Vendas ou Engajamento, configuração manual e "Destino das mensagens" > WhatsApp.
   - Só aparece se a conta cumprir critérios que a página não lista (whatsappbusiness.com).
   - A Conversions API for Business Messaging "enables access to purchase optimization" e cobre Cloud API e On-Premises; o cliente On-Premises expirou em 2025-10-23.
   - O texto é voltado a parceiros (Business Messaging Partners), sem deduplicação pela Meta.
   - **O app WhatsApp Business não é citado.** A conclusão da rodada 0 continua: compra no WhatsApp como evento de otimização = Fase 2 (tracking) e decisão operacional do dono.
4. **Advantage+:**
   - O público Advantage+ **não expande** localização, idade mínima, idioma nem exclusões de públicos personalizados, e vem ligado por padrão em conjuntos novos (Marketing API, Advantage+ Audience).
   - A configuração de campanhas de Vendas foi unificada em 2025 com Advantage+ ligado por padrão e posicionamentos Advantage+ recomendados (blog de desenvolvedores, 2025-06-03, localizado via busca).
   - Consequência: o raio é a única trava geográfica. Conferir se nenhuma opção de expansão de local está ligada.
5. **Localização:** fontes secundárias dizem que a Meta reduziu as opções a "pessoas que moram ou estiveram recentemente neste local". **Não há como restringir a moradores.** Quem passa pela área também é alcançado. Mitigação: o bairro de cada pedido no registro mostra a entrega fora da área. A Central de Ajuda não foi lida (não confirmado).
6. **Fase de aprendizado:** a página oficial não renderizou. Fontes secundárias citam cerca de 50 resultados em 7 dias. Com R$ 450/mês, isso exigiria custo por conversa ≤ R$ 2,10 (`ESTIMADO`: 450 ÷ (50 × 30/7) = 450 ÷ 214,3). Com evento de compra, seria inalcançável. **"Aprendizado limitado" é esperado e não justifica aumento de verba.** Justifica estrutura de um conjunto só.
7. **Álcool:** anúncio que mostra consumo de bebida alcoólica é tratado como anúncio de álcool, com idade mínima de 18 anos onde o país não está listado. O Brasil não aparece na lista (Transparency Center). Consequência: nada de álcool em cena (mantido da rodada 0).

**Localização dos 6 bairros (leitura pública feita nesta entrega, sem o nome do cliente nas buscas; agregadores de CEP, não Correios):**

| Bairro | O que foi achado | Origem | Situação para pino ou raio |
|---|---|---|---|
| Vila Itaim | Endereço da loja na Rua Cachoeira Mangaval. CEP divergente entre fontes (08190-360 ou 08190-350). Faixa do bairro 08110-720 a 08190-560 | `PÚBLICO` (qualeocep, cepsbrasil, ruacep; 2026-12-12) | **Utilizável:** pino no endereço, depois de conferir o CEP no Correios |
| Jardim Romano | Divisa Itaim Paulista/Jardim Helena, Zona Leste | `PÚBLICO` (ENT-12) | **Utilizável**, mas atenção: o bairro tem parte no distrito Jardim Helena |
| Vila Aymoré | Aparece como "Vila Aimoré", faixa de CEP 08190-000 a 08190-970, mesmo prefixo 08190 da loja (sugere vizinhança, mas não prova limite) | `PÚBLICO` (cepsbrasil, ruacep; 2026-12-12) | **Inconclusivo** (limites não traçados) |
| Jardim Silva Teles | CEPs 08160-xxx (ex.: Av. Marechal Tito); coordenada aproximada −23,497, −46,409 (listamais, citando IBGE) | `PÚBLICO` (ruacep, listamais; 2026-12-12) | **Inconclusivo** (ponto, não limite) |
| Vila Seabra | CEPs 08180-xxx. **Existe uma "Rua Itaim" na Vila Seabra** (08180-130) | `PÚBLICO` (ruacep, qualocep; 2026-12-12) | **Inconclusivo**; reforça R8 |
| Vila Nova Itaim | **Nenhum registro de bairro com esse nome** nas bases consultadas | `PÚBLICO` (busca sem resultado, 2026-12-12) | **Não localizado.** Perguntar ao dono uma rua de referência. Termo protegido (R8) |

**Escala:** bloqueada. Não há CPP medido, margem (S2), f (D2) nem capacidade por janela (S3).

## 3. Dados utilizados
| Dado | Valor | Origem | Fonte | Período |
|---|---|---|---|---|
| Investimento Meta | R$ 450/mês; configuração e resultados desconhecidos | DECLARADO | Dono via Eliasaf, resp. 8, 2026-12-12 | mensal |
| Gasto diário médio, se distribuído por igual | ≈ R$ 15/dia | ESTIMADO | 450 ÷ 30 | — |
| Área | Os 6 bairros acima | DECLARADO | Resp. 6 | — |
| Localização dos bairros | Tabela da seção 2 | PÚBLICO (parcial) | Agregadores de CEP, ENT-12; 2026-12-12 | — |
| CPP_max_próprio (f = 1), pedido de 1 lanche | ≥ 5,90 a ≤ 32,90, antes de embalagem, entrega e taxa | ESTIMADO | ENT-12 Art. 3 (25,90 − 20,00; 52,90 − 20,00) | — |
| Empate só do Meta | 450 ÷ M_próprio → ≈ 13,7 (M = 32,90) a ≈ 76,3 (M = 5,90) pedidos/mês | ESTIMADO | 450 ÷ 32,90; 450 ÷ 5,90 | mensal |
| CPP para o Meta cobrir sozinho G = 120 | ≤ R$ 3,75 | ESTIMADO | 450 ÷ 120 | mensal |
| Pedidos de delivery próprios | ~30 ("por mês" HIPÓTESE) | DECLARADO / HIPÓTESE | Resp. 2 e 6 | último mês |
| Capacidade | Até 100 pedidos/h, a confirmar; dias, horários, entregadores e atendentes desconhecidos | DECLARADO | Resp. 5; S3 | — |
| Atendimento | Uma atendente responde a maior parte | DECLARADO / HIPÓTESE | Resp. 10 | — |
| Instagram oficial | @entreirmaosburguers.oficial | DECLARADO | Resp. 1 | — |
| Ofertas | 10 hambúrgueres, R$ 25,90 a R$ 52,90; nada de desconto, combo ou preço novo | PÚBLICO / DECLARADO | Site 2026-12-12; resp. 7; R10 | — |
| Base de contatos | Consentimento sem prova → não vira público | DECLARADO | Resp. 11; R12 | — |
| Programação por horário | Só com orçamento vitalício (API); interface divergente segundo secundárias | PÚBLICO | Marketing API, 2026-12-12 | — |
| Objetivos e otimizações do clique para WhatsApp | ENGAGEMENT, LEADS, SALES, TRAFFIC; CONVERSATIONS em todos | PÚBLICO | Marketing API, 2026-12-12 | — |
| Mensagem pré-preenchida | `page_welcome_message` personalizável | PÚBLICO | Marketing API, 2026-12-12 | — |
| CAPI for Business Messaging | Cloud API (On-Prem expirou em 2025-10-23); compra só por ela; sem deduplicação; voltada a parceiros | PÚBLICO | developers.facebook.com, 2026-12-12 | — |
| Offline Conversions API | Descontinuada em maio de 2025 → Conversions API | PÚBLICO | Changelog v20.0 (via busca), 2026-12-12 | — |
| Advantage+ audience | Não expande local, idade mínima, idioma nem exclusões; padrão em conjuntos novos | PÚBLICO | Marketing API, 2026-12-12 | — |
| Raio mínimo | 1 km | PÚBLICO | ENT-03 (Basic Targeting, 2026-12-12) | — |
| Fase de aprendizado | ~50 resultados em 7 dias | PÚBLICO (secundário) | Madgicx, Jon Loomer; página oficial não carregou | — |
| Álcool | Idade mínima de 18 onde o país não está listado; mostrar consumo = anúncio de álcool | PÚBLICO | transparency.meta.com, 2026-12-12 | — |

## 4. Recomendações
Todas são recomendações ao dono. Ele executa ou autoriza; o PGI não toca na conta.

| # | Recomendação | Plano de execução | Recursos | Nível de ação | Requer aprovação? |
|---|---|---|---|---|---|
| 1 | **Manter os R$ 450/mês, sem aumento, enquanto VA1–VA4 rodam** | Nenhuma mudança de valor. Alterações de forma (vitalício, consolidação) preservam o valor mensal por fórmula (AP-M5, AP-M6) | Dono | recomendar | sim (D7) |
| 2 | **Pedir a S5 no formato fechado** (1 exportação + 11 prints) | Art. 2, enviado pelo orquestrador com S1–S3 ou logo depois | Dono (S6) | recomendar | não (pedido de dado) |
| 3 | **`Ref: M-{PEÇA}` em todo anúncio ativo, já** (VA2) | AP-M1. Funciona antes da auditoria, com código `X` | Dono; atendente registra; tracking **sem especialista ativo** | preparar_alteracao | sim (D7) |
| 4 | **Rodar o checklist VA1 sobre a S5** e classificar cada achado (desperdício evidente / a medir / ok) | Art. 1. Responsável: E3 (este especialista), quando a S5 chegar | E3; orquestrador | analisar | não |
| 5 | **Corrigir já o desperdício evidente** que a VA1 encontrar | AP-M2 (geografia), AP-M3 (objetivo e destino), AP-M4 (públicos), AP-M7 (criativos) | Dono | preparar_alteracao | sim (D7) |
| 6 | **Consolidar em 1 campanha / 1 conjunto / 2–4 anúncios** com o mesmo valor total | AP-M5 | Dono | preparar_alteracao | sim (D7) |
| 7 | **Programação só nas janelas abertas com C_ociosa > 0**, depois da S3 | AP-M6 (vitalício com o mesmo valor por fórmula) | Dono; S3 | preparar_alteracao (condicionada) | sim (D7) |
| 8 | **Decidir manter, corrigir ou pausar parte pela regra do Art. 3** depois de ≥ 2 semanas de `Ref` | VA3 → VA4 | E3 lê; dono decide | recomendar | sim (D7) |
| 9 | **Ângulos sem oferta:** V (6 bairros, vizinhança Zona Leste), L (do balcão para casa), A (produto) e, depois, P (prova real) | Art. 5. Copy **sem especialista ativo** | Fotos e vídeos reais (dono) | recomendar | sim |
| 10 | **Testes sequenciais, uma variável por vez**, com duração calculada pela verba atual | Art. 6 | — | recomendar | sim |
| 11 | **Aumento: só em fórmula, "DECISÃO DO DONO"** | Art. 8 | Dono | recomendar | sim (D8) |
| 12 | **Trava de gasto na conta** (limite de gasto), com valor por fórmula | AP-M9 | Dono | preparar_alteracao | sim |

## 5. Justificativas
| # | Por que | Dados que sustentam | Alternativa descartada e motivo |
|---|---|---|---|
| 1 | Pausar sem dado pode cortar pedidos reais. Aumentar sem dado viola "gargalo antes de orçamento" | Resp. 8; G1, G2 | Pausar tudo já: decisão às cegas. Aumentar: proibido |
| 2 | Sem configuração não há VA1. A lista fechada evita idas e vindas | S5 pendente | "Mande o que tiver": volta incompleto |
| 3 | O `Ref` é a única ligação anúncio → pedido sem integração nova | Doc. `page_welcome_message`; 99-plano | Esperar pixel e CAPI: Fase 2, e a verba segue cega |
| 5 | Pedido fora da área não pode ser entregue. Destino iFood viola R11. Lista sem prova viola R12 | R7, R11, R12, R13 | Medir antes de corrigir: paga por resultado que não pode virar pedido válido |
| 6 | Com ≈ R$ 15/dia, cada conjunto extra divide um volume que já não sai do aprendizado | Seção 2, item 6 (`ESTIMADO`) | Um conjunto por bairro: fragmenta e nenhum chega a N_min |
| 7 | R5/R6 exigem horário; a API exige vitalício para programar | Marketing API, 2026-12-12 | Diário sem programação: veicula com a loja fechada ou no pico |
| 8 | Com N pequeno, a incerteza é ~1/√N; limites assimétricos evitam concluir "abaixo do teto" com o teto otimista | 99-plano; ENT-12 Art. 3 | Usar um teto único antes da S2: o teto otimista (32,90) faria parecer bom o que pode estar no prejuízo |
| 9 | O balcão já conhece o produto (H7). Área explícita tira a pergunta da conversa (H1) | ENT-12 H1, H7 | Ângulo de oferta: não autorizado (R10, R22) |
| 10 | Dois braços disputando R$ 450 dobram o tempo até N_min | Art. 6 (`ESTIMADO`) | Testar ângulo, horário e público juntos: nenhuma conclusão |

## 6. Hipóteses
Durações calculadas como `ESTIMADO`, sobre parâmetros `HIPÓTESE` (N_min = 10, k = 3, s = 20%) a aprovar pelo dono (D-G4 da rodada 0).

| Hipótese | Como testar | Métrica | Duração | Critério de sucesso |
|---|---|---|---|---|
| H6-M. Com a configuração corrigida, o Meta gera pedidos com CPP ≤ CPP_max_próprio | T1 (Art. 6) | CPP_M = gasto ÷ pedidos confirmados com `Ref M` | ≥ 14 dias, até N_min ou 28 dias | Abaixo do limite inferior fora da faixa (Art. 3) |
| HL. O ângulo L (balcão → casa) tem CPP menor que V | T2 | CPP por `Ref` (M-L1 × M-V1) | ≈ 2 × N_min × CPP_esperado ÷ gasto diário (fórmula; CPP_esperado vem do T1) <!-- Orquestrador, E7: exemplo com entrada arbitrária removido (ajuste 7 da auditoria). --> | CPP_L < CPP_V fora das duas faixas, sem queda do balcão nos mesmos dias (R4) |
| HJ. Veicular só fora do pico do balcão não piora o CPP e reduz a 1ª resposta | T3 (depois da S3) | CPP_M; mediana da 1ª resposta | 2 ciclos de 14 dias | CPP igual ou menor; mediana menor |
| HE. O público de engajamento do Instagram oficial (sem lista de contatos) converte a um CPP menor | T4 (depois de T1 aprovado) | CPP por conjunto | até N_min por conjunto | Menor fora da faixa |
| HR. O `Ref` pré-preenchido sobrevive na maioria das conversas | Planilha de turno: conversas vindas de anúncio com e sem `Ref` | % com `Ref` | 2 semanas | Definir com a linha de base. Se baixo, a atendente pergunta a origem (DECLARADO) |

## 7. Riscos
| Risco | Probabilidade | Impacto | Mitigação |
|---|---|---|---|
| O cliente apaga o texto pré-preenchido e o pedido fica sem `Ref` (subatribuição: CPP parece pior) | média | alto | HR; "como nos conheceu" como DECLARADO, separado (R17); nunca somar sem rótulo |
| Editar o anúncio para pôr o `Ref` reinicia o aprendizado e zera curtidas e comentários do post | alta | baixo | Aceitável: hoje nada é medido. Fazer todas as edições de uma vez |
| Raio mínimo de 1 km maior que os bairros (transbordo fora da área) | média | médio | Conflito escalado (seção de conflitos); bairro no registro; exclusões de local, se a interface permitir (conferir) |
| "Moram ou estiveram recentemente": alcança quem passa pela área | alta | médio | Bairro no registro; pedidos fora da área contados como gatilho de pausa (ENT-03 Art. 8) |
| Período de festas (24/12 a 01/01) distorce a leitura de VA2 | alta | médio | Marcar esses dias; não usá-los como base de comparação; prolongar VA2 (`HIPÓTESE` de demanda atípica) |
| Conversas do anúncio no pico sobrecarregam a única atendente | média | alto | R6; quebra por hora na S5; AP-M6 depois da S3 |
| Mensagens chegando por Messenger ou Direct, que ninguém olha | desconhecida | médio | VA1 item 3: destino só WhatsApp (opção multidestino a conferir na interface) |
| Concluir "acima do teto" por falha de registro | média | alto | Antes de qualquer pausa por CPP: taxa de registro ≥ 95% (`HIPÓTESE`) e `Ref` presente em 100% dos anúncios |
| Canibalização: o cliente de balcão vê o anúncio L e troca a visita pela entrega | média | alto | R4: balcão diário no registro; L mira ocasião nova (dia sem visita) |
| Tema de fé virar segmentação | baixa | alto | R13; VA1 item 5 |

## 8. Indicadores
| Indicador | Tipo | Linha de base e origem | Meta | Prazo |
|---|---|---|---|---|
| CPP_M = gasto Meta ÷ pedidos confirmados com `Ref M` | negócio (decide) | sem dado | < L_inf × (1 − 1/√N) (Art. 3) | VA3 |
| Margem por pedido atribuído = M_próprio − CPP_M | negócio | sem dado (S2) | > margem mínima (D2) | após S2 |
| Pedidos `Ref M` com M > 0 por mês (contribuição para 5 × B, R24) | negócio | 0 medidos | = gasto ÷ CPP_M; reportar só confirmados | mensal |
| Pedidos totais da loja e margem total nos mesmos dias (freio) | negócio | sem dado | ≥ base | contínuo |
| Taxa de registro (pedidos com origem ÷ caixa) | qualidade | sem dado | ≥ 95% (`HIPÓTESE`) | antes de VA3 |
| % de anúncios ativos com `Ref` | qualidade | 0% (HIPÓTESE) | 100% | D0 |
| % de pedidos `Ref M` fora dos 6 bairros | qualidade / desperdício | sem dado | 0 | por ciclo |
| % de conversas vindas de anúncio com `Ref` | qualidade | sem dado | medir | 2 semanas |
| Conversão de conversas `Ref M` em pedido | apoio | sem dado | ≥ conversão geral | por ciclo |
| Custo por conversa, frequência, CTR, CPM | apoio (nunca decide) | RASTREADO após S5 | — | por ciclo |

## 9. Próxima ação
- **O quê:** (1) o orquestrador envia ao dono o Art. 2 (prints e exportação) e a AP-M1 (`Ref`) para decisão; (2) quando a S5 chegar, novo PEDIDO à E3 para rodar o Art. 1 e preencher o "antes" das AP-M2 a AP-M9; (3) VA2 começa no dia em que o dono aplicar a AP-M1 (D0).
- **Quem:** orquestrador → dono; depois E3.
- **Depende de:** G3 (Eliasaf); S5; S3 para a AP-M6.
- **Quando:** S5 e AP-M1 nesta semana. VA3 em D0 + 14 dias, no mínimo, prolongando se D0 + 14 cair no período de festas.

## Lacunas
| Dado que falta | Impacto | Quem pode fornecer |
|---|---|---|
| S5: exportação e prints (Art. 2) | Sem VA1; o "antes" de toda AP fica "a verificar na S5" | Dono |
| O que compõe os R$ 450: Gerenciador, impulsionamentos do app ou ambos | Escopo da auditoria | Dono |
| S3: dias, horários, entregadores, atendentes; pico do balcão | Programação (AP-M6); C_ociosa; R6 | Dono |
| S2 e D2: M_próprio por pedido e f | L_inf e L_sup definitivos | Dono (financeiro **sem especialista ativo**) |
| Existência de pixel/dataset e eventos | Item 7 da VA1; ramo site da árvore | Dono (print P6); tracking **sem especialista ativo** |
| Limites dos bairros Vila Aymoré, Jardim Silva Teles e Vila Seabra; Vila Nova Itaim não localizada; CEP da loja | Pinos e raio inscrito (AP-M2) | Orquestrador (mapa) + dono (rua de referência de cada bairro) |
| Se as opções de exclusão de local e de destino só WhatsApp existem na interface atual | AP-M2, AP-M3 | Conferir na montagem (dono, com print) |
| Nome do campo de mensagem pré-preenchida na interface em português | AP-M1 | Conferir na montagem |
| Vigência dos preços do site | Preço em anúncio (R10) | Dono |
| Fotos e vídeos reais; avaliações reais com permissão | Ângulos A, L e P | Dono |
| S6: quem administra a conta | Quem aplica as AP | Dono |

## Dependências e conflitos
- **Tracking: sem especialista ativo (Fase 2).** Dependem dele:
  - `Ref` gravado pelo carrinho do site (M7), que habilitaria o ramo site;
  - pixel com consentimento de cookies;
  - devolução do pedido confirmado à Meta pela Conversions API (eventos offline, porque a Offline Conversions API foi descontinuada);
  - CAPI for Business Messaging (exige Cloud API ou parceiro, mudança operacional do dono).
  Até lá, a atribuição é manual, por `Ref` no caixa.
- **Copy: sem especialista ativo (Fase 2).** Os textos do Art. 5 são **RASCUNHO DE REFERÊNCIA**, incluindo o texto pré-preenchido.
- **Financeiro: sem especialista ativo (Fase 3).** L_inf e L_sup só como fórmula e faixa.
- **E4 (Google):** mesmo registro e mesmo padrão `Ref`. Um pedido tem uma única origem paga (99-plano). Os R$ 150 seguem a mesma regra do Art. 3 com o próprio N.
- **E5 (follow-up):**
  - a atendente registra o `Ref` no momento da confirmação;
  - a primeira resposta já traz os 6 bairros;
  - a carga de atendimento das conversas de anúncio entra no cálculo de C_ociosa;
  - retomadas suspensas em janela sem folga.
- **Orquestrador:** localizar os limites dos 3 bairros inconclusivos e da Vila Nova Itaim; validar os códigos novos `X` e `L` no padrão único.
- **Conflito 1: R7 × raio mínimo de 1 km.**
  - Se a distância do pino ao limite mais próximo da área for < 1 km, nenhum raio inscrito existe, e o mesmo vale para pinos dentro de bairros pequenos.
  - Opções para o orquestrador levar ao dono: (a) não veicular geografia que não caiba; (b) aceitar o menor raio possível com transbordo medido (bairro no registro), como **exceção explícita a R7**; (c) incluir pinos e excluir as áreas de transbordo, se a interface permitir exclusão por raio (conferir).
  - **A E3 não escolhe:** a decisão é sobre uma restrição aprovada no G2.
- **Conflito 2: R5/R6 × orçamento diário atual (provável).** Resolvido sem mudar valor. Vitalício = valor mensal atual × (dias do período ÷ dias do mês) (AP-M6).
- **Conflito 3: medir antes × corrigir antes.** Corrigir primeiro só o desperdício evidente, que não pode gerar pedido válido. O restante é medido antes de mexer (Art. 3).

## Aprovações necessárias
Nenhum registro `APR-` foi criado. Cada item vira um registro do dono, por escrito.
- [ ] **D7. DECISÃO DO DONO:** manter os R$ 450/mês sem aumento enquanto VA1–VA4 rodam.
- [ ] **D7. DECISÃO DO DONO:** AP-M1 (`Ref` em todos os anúncios).
- [ ] **D7. DECISÃO DO DONO:** AP-M2, AP-M3, AP-M4 e AP-M7, cada uma só se a VA1 achar o problema.
- [ ] **D7. DECISÃO DO DONO:** AP-M5 (consolidação) e AP-M6 (vitalício com programação, depois da S3).
- [ ] **D7. DECISÃO DO DONO:** resultado da VA3 (manter, corrigir ou pausar parte).
- [ ] AP-M9: trava de gasto na conta.
- [ ] Parâmetros N_min = 10, k = 3, s = 20% e taxa de registro ≥ 95% (`HIPÓTESE`; D-G4 da rodada 0).
- [ ] Exceção ou não a R7 se o raio de 1 km não couber (conflito 1). Decisão do responsável e do dono.
- [ ] Ângulos e criativos (fotos reais; textos finais quando houver copy).
- [ ] **D8. DECISÃO DO DONO:** qualquer aumento, só pelo Art. 8.

## Artefatos

### Artefato 1. Checklist VA1 (aplicar sobre a S5)
Para cada item: o que olhar, onde (código do Art. 2), o que é **desperdício evidente** (corrigir sem esperar CPP) e a recomendação ao dono (D7).

| # | Item | Fonte | Desperdício evidente se… | Recomendação (D7) |
|---|---|---|---|---|
| 1 | Composição dos R$ 450 | E1, P8, P9 | Gasto real (fatura) muito diferente do declarado, ou impulsionamentos do app fora do Gerenciador | Registrar o gasto real como RASTREADO; auditar impulsionamentos pelos mesmos itens |
| 2 | Objetivo da campanha | P3, E1 | Reconhecimento/alcance, engajamento com a publicação, visitas ao perfil, curtidas | AP-M3: Vendas ou Engajamento com destino WhatsApp, otimização Conversas |
| 3 | Destino e local da conversão | P4, P5 | iFood (R11); perfil do Instagram (sem `Ref` possível); Messenger ou Direct sem atendimento | AP-M3: só WhatsApp do pedido |
| 4 | Geografia | P1 (mapa) | Cidade inteira, estado, raio além dos 6 bairros, local digitado "Itaim" ou resolvido para o Itaim Bibi, expansão de local ligada | AP-M2 |
| 5 | Públicos | P1, P7 | Lista de clientes enviada (R12, sem prova); semelhante criado dessa lista; interesse ligado a religião ou crença, inclusive substituto temático (R13); dado do iFood (R14) | AP-M4 |
| 6 | Idade e posicionamentos | P1, E1 (quebra por posicionamento) | Idade abaixo de 18 com bebida em cena | Corrigir o criativo (AP-M7). Posicionamento: só observar e testar, nada de corte sem CPP |
| 7 | Pixel, dataset e evento | P4, P6 | "Purchase" disparado no clique de finalizar o carrinho, lido como venda (R1) | Renomear a leitura (é "pedido enviado"); tracking **sem especialista ativo** |
| 8 | Orçamento e programação | P2, E1 (quebra por hora) | Veiculação 24 h, com gasto relevante com a loja fechada (depois da S3) | AP-M6 (condicionada à S3) |
| 9 | Estrutura | E1 | Mais de 1 conjunto ativo ou anúncios disputando os R$ 450 | AP-M5 |
| 10 | Criativos e textos | P5 | Preço diferente do site ou sem vigência confirmada; desconto, frete grátis, combo, urgência ou escassez (R10); álcool; "Itaim" sem "Zona Leste" (R8); outro Instagram como identidade (R15); superlativo não comprovável | AP-M7: pausar o anúncio ou trocar o texto |
| 11 | Frequência, CTR e custo por resultado por anúncio | E1 | Não há "evidente" aqui sem pedido. Só apoio para a troca de criativo (Art. 7) | Nenhuma ação sem CPP |
| 12 | Qualidade da conta | P10 | Anúncios reprovados, restrições | Corrigir pela política; nunca contornar |
| 13 | Janela de atribuição e fuso da conta | P3, P9 | — (registro) | Anotar e manter igual entre períodos |
| 14 | `Ref` | P5 | Anúncio ativo sem `Ref` | AP-M1 |

**Saída da VA1:** tabela "achado → classificação (evidente / a medir / ok) → AP correspondente", com o "antes" preenchido a partir dos prints.

### Artefato 2. O que pedir ao dono (S5): lista exata
> Instruções ao dono: recortar dos prints qualquer nome, telefone ou conversa de cliente (LGPD, R18). Os arquivos entram só em `data/imports/` (fora do Git). Nenhuma senha, token ou acesso é enviado.

| Código | Pedido | Onde fica | Para quê |
|---|---|---|---|
| E1 | **Exportação do Gerenciador de Anúncios no nível de anúncio**, últimos 30 dias (90 dias, se houver), detalhada por dia, em CSV ou XLSX. Colunas: campanha, conjunto, anúncio, objetivo, veiculação, tipo e valor do orçamento, valor usado, impressões, alcance, frequência, resultados, indicador de resultado, custo por resultado, cliques no link, CTR (link), conversas por mensagem iniciadas, custo por conversa, compras (se houver). **Repetir com as quebras** "hora do dia (fuso do anunciante)", "idade" e "posicionamento" | Gerenciador > Campanhas > Relatórios > Exportar | VA1 itens 1, 2, 6, 8, 9, 11 |
| P1 | Print da tela **Público** de cada conjunto ativo: mapa com pino e raio visível, lista de locais incluídos e excluídos, idade, segmentação detalhada, chave do público Advantage+, públicos personalizados incluídos e excluídos | Conjunto > Editar > Público | Itens 4, 5, 6 |
| P2 | Print de **Orçamento e programação** de cada conjunto (diário ou vitalício, datas, programação de anúncios) | Conjunto > Editar | Item 8 |
| P3 | Print da **campanha**: objetivo, orçamento da campanha Advantage+ ligado ou não, configuração de atribuição | Campanha > Editar | Itens 2, 13 |
| P4 | Print de **local da conversão** e **meta de desempenho** de cada conjunto (site, mensagens/WhatsApp, app, perfil, ligações) | Conjunto > Editar | Itens 3, 7 |
| P5 | Print de **cada anúncio ativo**: prévia (imagem ou vídeo + texto) e destino (URL completa com parâmetros, ou número de WhatsApp + mensagem pré-preenchida) | Anúncio > Editar | Itens 3, 10, 14 |
| P6 | Print do **Gerenciador de Eventos**: datasets/pixels, eventos recebidos nos últimos 28 dias, domínio verificado | Gerenciador de Eventos | Item 7 |
| P7 | Print da lista de **públicos** (tipo, origem, data de criação). Só a lista, nunca o conteúdo | Ferramentas de público | Item 5 |
| P8 | Print das **promoções ou impulsionamentos feitos pelo app do Instagram** nos últimos 90 dias (objetivo, público, valor) | Instagram > Painel profissional > Anúncios | Item 1 |
| P9 | Print de **Cobrança**: gasto do último mês, limite de gasto da conta (se houver), fuso e moeda da conta | Configurações de cobrança | Itens 1, 13; AP-M9 |
| P10 | Print da **Qualidade da conta** | Business Suite > Qualidade da conta | Item 12 |
| P11 | Print do **número de WhatsApp vinculado** à página/Instagram (só o vínculo, sem conversas) e se o atendimento usa o app WhatsApp Business | Configurações da página > WhatsApp | Item 3; AP-M1 |
| Texto | Respostas curtas: quem gerencia (S6); desde quando roda; se os R$ 450 incluem impulsionamentos; uma rua de referência de cada bairro, sobretudo da Vila Nova Itaim | Dono | Itens 1, 4 |

### Artefato 3. Regra de decisão sobre a verba atual (VA3 → recomendação ao dono, D7)
**Definições.**
- S = gasto Meta no período; N = pedidos confirmados (D1) com `Ref M` registrados no caixa; CPP_obs = S ÷ N.
- **Limites:**
  - Antes de S2 e D2: L_inf = 5,90 e L_sup = 32,90 por pedido de 1 lanche (`ESTIMADO`, ENT-12 Art. 3).
  - Com pedido de vários lanches, usar a conta por pedido: ticket − nº de lanches × 20,00 para L_inf (`HIPÓTESE` CMV ≤ 20) e ticket − CMV real para L_sup quando houver.
  - Depois de S2 e D2: L_inf = L_sup = M_próprio × f.
- **Faixa:** δ = 1/√N (N = 10 → ±32%; `ESTIMADO`: 1/√10 ≈ 0,32).
- **Pré-condições para qualquer leitura:** 100% dos anúncios com `Ref`; taxa de registro ≥ 95% (`HIPÓTESE`); período ≥ 14 dias; dias de festas marcados.

| Ordem | Condição | Leitura | Recomendação ao dono (D7) |
|---|---|---|---|
| 0 | Achado "evidente" na VA1 | Configuração impede pedido válido | **Corrigir já** (AP-M2/3/4/7), independente do CPP. Pausar só a parte que não puder ser corrigida (ex.: destino iFood sem alternativa) |
| 1 | Freio: pedidos totais ou margem total abaixo da base nos mesmos dias (R4), ou janela sem C_ociosa (R6) | Operação ou canibalização | Pausar a janela ou a parte afetada e revisar |
| 2 | N = 0 e S ≥ k × L_sup (k = 3 → S ≥ R$ 98,70 ≈ 6,6 dias a R$ 15/dia; `ESTIMADO`: 3 × 32,90; 98,70 ÷ 15) | Nenhum pedido com o teto otimista | Conferir o registro (pré-condições). Se ok: **corrigir a configuração** uma vez (ângulo, destino, programação) e reler. Sem pedido de novo: **pausar a campanha** |
| 3 | N ≥ 1 e CPP_obs > L_sup × (1 + δ) | Acima do teto, mesmo com o teto otimista, fora do ruído | Corrigir a configuração se a VA1 achou pontos "a medir". Senão, **pausar a parte** (anúncio ou campanha) |
| 4 | N ≥ N_min e CPP_obs < L_inf × (1 − δ) | Abaixo do teto, mesmo com o teto pessimista | **Manter.** Fica elegível para análise de D8 só depois de V1–V6 (Art. 8) |
| 5 | Qualquer outro caso | **Inconclusivo** | **Manter sem mudança** e prolongar até N_min ou 28 dias. Depois de 28 dias inconclusivos: levar ao dono a escolha entre manter mais 28 dias ou pausar, com a conta |

**Exemplo de leitura (`ESTIMADO`, ilustrativo, não é previsão).** Gasto de 28 dias ≈ R$ 420 (15 × 28) e N = 5 → CPP_obs = 84; L_sup × (1 + 1/√5) = 32,90 × 1,447 ≈ 47,6 → 84 > 47,6 → linha 3: acima do teto.

**Nível de anúncio:** pausar um anúncio só se ele tiver gasto ≥ k × L_sup, com CPP pela linha 3 e outro anúncio do conjunto abaixo de L_sup. Senão, mantém (ENT-03 Art. 8, com L_sup).

### Artefato 4. Alterações preparadas (nível 3; todas DECISÃO DO DONO, D7)
D0 = data em que o dono aplicar (registrar a data real). Todo "antes" desconhecido = **a verificar na S5**. Desfazer = restaurar o "antes" registrado nos prints da S5, guardados antes de aplicar.

| AP | Onde | Antes → depois | Motivo (ENT de origem) | Risco | Como desfazer | Indicador e verificação |
|---|---|---|---|---|---|---|
| **AP-M1** `Ref` | Cada anúncio ativo (nível anúncio) | Mensagem pré-preenchida: a verificar na S5 (padrão da Meta: "Hello! Can I get more info on this?") → texto curto terminado em `Ref: M-X1`, `M-X2`… (um código por anúncio existente). Se o destino for o site: UTM do 99-plano com `utm_content=M-X{n}`; só conta se o carrinho levar o código (M7, Fase 2) | VA2 (ENT-12 Art. 6); 99-plano | Reinicia o aprendizado; perde o histórico social do post; o cliente pode apagar o texto | Restaurar o texto antigo (print P5) | % de anúncios com `Ref` = 100% em D0; % de conversas com `Ref` em D0 + 7; primeira leitura VA3 em D0 + 14 |
| **AP-M2** Geografia | Público do conjunto | Local atual: a verificar na S5 (P1) → pino na loja (CEP conferido no Correios) com **raio inscrito** (≤ distância ao limite mais próximo dos 6 bairros, mínimo 1 km) **ou** pinos por bairro, cada um inteiro dentro do bairro. **Utilizáveis já:** Vila Itaim, Jardim Romano. **Dependem do mapa:** Vila Aymoré, Jardim Silva Teles, Vila Seabra; Vila Nova Itaim não localizada. Nunca digitar "Itaim"; expansão de local desligada | R7, R8 (ENT-12); ENT-03 Art. 4 | Alcance menor; conflito 1 se 1 km não couber | Restaurar os locais antigos (P1) | % de pedidos `Ref M` fora dos 6 bairros = 0; checar em D0 + 7 e D0 + 14 |
| **AP-M3** Objetivo e destino | Campanha e conjunto | Objetivo e destino atuais: a verificar na S5 → objetivo **Vendas** (ou Engajamento), local da conversão **Mensagens > só WhatsApp** do pedido, otimização **Conversas** (compra só se aparecer como elegível: Fase 2). Nome dos campos: conferir na interface | ENT-03 Art. 3 (ramo 2); R11; doc. clique para WhatsApp 2026-12-12 | Conversa ≠ pedido (risco alto, ENT-03 Art. 1.5); nova fase de aprendizado | Duplicar a campanha antiga pausada antes de mudar e reativá-la | CPP_M (Art. 3) em D0 + 14 / N_min; custo por conversa só apoio |
| **AP-M4** Públicos | Conjunto e Ferramentas de público | Públicos atuais: a verificar na S5 (P1, P7) → excluir do uso listas de clientes sem prova, semelhantes derivados delas, interesses ligados a crença e dados do iFood. Manter amplo / Advantage+ dentro do raio | R12, R13, R14 (ENT-12) | Público menor | Reincluir (**não recomendado**: violaria R12/R13) | Nenhum público proibido ativo em D0 |
| **AP-M5** Consolidação | Conta | Estrutura atual: a verificar na S5 (E1) → 1 campanha, 1 conjunto, 2–4 anúncios. **Orçamento do conjunto = soma dos orçamentos ativos hoje** (mesmo valor mensal; nenhum valor novo) | Seção 2, item 6 (ENT-13); Skill §9 | Perde o histórico dos conjuntos encerrados | Reativar os conjuntos antigos pausados (não excluídos) | Gasto mensal = antes (± variação da plataforma); CPP_M em VA3 |
| **AP-M6** Programação | Conjunto | Orçamento e horário atuais: a verificar na S5 (P2) → **vitalício** com data de término, **Verba_vitalícia = gasto mensal atual × (dias do período ÷ dias do mês)**, programação = janelas abertas com C_ociosa_j > 0, menos a folga antes de fechar (dono). **Condicionada à S3** | R5, R6 (ENT-12); Marketing API 2026-12-12 | Entrega concentrada em poucas janelas; vitalício cria data de término | Voltar ao diário do "antes" | % do gasto em janela sem folga = 0 (quebra por hora) em D0 + 7; mediana da 1ª resposta |
| **AP-M7** Criativos | Anúncios | Criativos atuais: a verificar na S5 (P5) → pausar ou trocar texto de anúncio com preço não confirmado, desconto, frete grátis, combo, urgência, álcool, "Itaim" sem "Zona Leste" ou outro Instagram. Substituir por V1, L1, A1 (Art. 5) com fotos reais | R8, R10, R15 (ENT-12); política de álcool | Menos anúncios até os novos ficarem prontos | Reativar o anúncio pausado | Nenhum anúncio fora das regras em D0 |
| **AP-M8** Pausa de parte (modelo) | Anúncio, conjunto ou campanha indicado pela VA3 | Ativo → pausado (nunca excluído) | Art. 3, linha 2 ou 3 (ENT-13) | Cortar pedido real se o registro falhou | Reativar | Pedidos totais e `Ref` nos 14 dias seguintes, mesmos dias |
| **AP-M9** Trava | Configurações de cobrança | Limite de gasto da conta: a verificar na S5 (P9) → **limite = gasto acumulado atual + verba do período aprovada pelo dono** (fórmula; nenhum valor proposto) | ENT-03 M4 | A campanha para ao atingir o limite | Remover ou elevar o limite (decisão do dono) | Gasto ≤ aprovado ao fim do período |

**Ordem sugerida:** AP-M1 (já, sem S5) → S5 → AP-M2/3/4/7 se "evidente" → AP-M5 → VA2 de ≥ 14 dias → VA3 → AP-M8 se a regra indicar. A AP-M6 entra quando a S3 chegar. Se D0 for antes de 2026-12-24, a leitura de D0 + 14 cai nas festas: prolongar.

### Artefato 5. Ângulos e briefings (nove elementos)
> Copy **sem especialista ativo** (Fase 2): os textos são RASCUNHO DE REFERÊNCIA.
> Restrições comuns (ENT-03 Art. 6, mantidas):
> - Só fotos e vídeos reais.
> - "Vila Itaim, Zona Leste" sempre junto.
> - Identidade @entreirmaosburguers.oficial.
> - Sem desconto, combo, frete grátis, urgência ou escassez (R10).
> - Preço só com vigência confirmada pelo dono.
> - Sem álcool.
> - Fé só no tom.
> - Nenhuma menção ao iFood.

**Mantidos da ENT-03 com ajustes (não repetidos):**
- **A (Apetite), `M-A1`:** ENT-03 Art. 6 Briefing A, com o desenvolvimento trocado de "área e horário depois da P5/P6" para "6 bairros já; horário depois da S3".
- **P (Prova), `M-P1`:** igual, só quando houver avaliações reais.
- **C (Compartilhar):** só com vários hambúrgueres reais, sem porções ou bebidas até a S4 e sem "combo" (D5).
- **R (Recompra):** **bloqueado** (R12; sem lista com prova).

**Briefing V: Vizinhança Zona Leste + "entregamos nos 6 bairros", `M-V1` (substitui o V da ENT-03)**

| Campo | Conteúdo |
|---|---|
| Origem / formato | ENT-13, campanha única · Feed 4:5 + Stories/Reels 9:16 (6–10 s) |
| 1. Objetivo | Pedido no WhatsApp sem conversa prévia sobre área (H1); conversa com `Ref: M-V1` |
| 2. Público | Moradores dos 6 bairros que pedem delivery; consciência média (conhecem o bairro, talvez não a loja) |
| 3. Dor ou desejo | "Será que entrega aqui?" |
| 4. Proposta de valor | Hamburgueria artesanal de família da Vila Itaim, Zona Leste, que entrega no seu bairro |
| 5. Gancho | Nos primeiros 2 s: a lista dos 6 bairros na tela sobre um lanche real |
| 6. Desenvolvimento | 2–3 lanches reais com nome; "peça pelo WhatsApp"; horário só depois da S3; taxa só depois da S2 |
| 7. Prova | Fachada e cozinha reais (permissão de imagem); área = declarada pelo dono (resp. 6) e publicada no site |
| 8. CTA | "Enviar mensagem" → WhatsApp com `Ref: M-V1` |
| 9. Hipótese de conversão | Responder a área no anúncio reduz as conversas só sobre área e o CPP (H1) |
| Variações | Gancho: lista de bairros × "da Vila Itaim, Zona Leste, para o seu bairro" |
| Restrições | Grafias "Vila Aymoré" e "Vila Nova Itaim" como o dono escreve, até confirmar; não citar bairro fora da lista |
| Referência (RASCUNHO) | "Da Vila Itaim, Zona Leste: entregamos na Vila Itaim, Jd. Romano, Vila Nova Itaim, Vila Seabra, Jd. Silva Teles e Vila Aymoré. Peça pelo WhatsApp." |

**Briefing L: "Já conhece do balcão? Peça em casa", `M-L1` (novo, H7)**

| Campo | Conteúdo |
|---|---|
| Origem / formato | ENT-13, campanha única · Reels/Stories 9:16 (6–12 s) + Feed 4:5 |
| 1. Objetivo | Primeiro pedido de delivery de quem já comprou no balcão, em ocasião nova (R22); conversa com `Ref: M-L1` |
| 2. Público | Mesmo público geográfico (não há lista do balcão; R12). O ângulo seleciona pela mensagem quem reconhece a loja. Consciência alta |
| 3. Dor ou desejo | "Gosto do lanche, mas hoje não quero sair de casa" |
| 4. Proposta de valor | O mesmo lanche do balcão, entregue em casa nos 6 bairros |
| 5. Gancho | Balcão real da loja → corte para o lanche chegando numa porta (cena encenada pela equipe, identificada como tal se houver ator) |
| 6. Desenvolvimento | "Mesmo lanche, mesma cozinha"; como pedir (WhatsApp); os 6 bairros |
| 7. Prova | Imagens reais do balcão e da equipe (permissão de imagem); nada de depoimento inventado |
| 8. CTA | "Enviar mensagem" → WhatsApp com `Ref: M-L1` |
| 9. Hipótese de conversão | Quem já provou converte com menos fricção: CPP_L < CPP_V (HL). Risco: canibalizar o balcão, medido por R4 |
| Variações | Gancho: balcão → porta × "já pediu no balcão?" em texto |
| Restrições | Sem incentivo para trocar balcão por entrega (R22); sem "mais barato", brinde ou frete |
| Referência (RASCUNHO) | "Já conhece a gente do balcão? O mesmo lanche chega na sua casa, nos 6 bairros que a gente entrega. Chama no WhatsApp." |

### Artefato 6. Plano de testes (sequencial; uma variável por vez)
Fórmula de duração (`ESTIMADO`): dias ≈ n_braços × N_min × CPP_esperado ÷ gasto diário (≈ 15). O CPP_esperado é desconhecido. Antes de cada teste, recalcular com o CPP_obs do T1.

| # | Variável | Métrica que decide | Duração | Critério | Pré-condição |
|---|---|---|---|---|---|
| T0 | Nenhuma (registro) | Taxa de registro; % com `Ref` | 2 semanas | ≥ 95% (`HIPÓTESE`) | AP-M1 |
| T1 | Configuração corrigida (go / no-go) | CPP_M (Art. 3) | ≥ 14 dias, até N_min ou 28 dias | Linha 4 do Art. 3 | VA1 + AP corrigidas |
| T2 | Ângulo L × V (mesmo conjunto) | CPP por `Ref` | Fórmula com 2 braços. Se a Meta concentrar a entrega num anúncio, usar o teste A/B do Gerenciador (disponibilidade para mensagens: conferir) | CPP_L < CPP_V fora das faixas; balcão sem queda | T1 não reprovado |
| T3 | Programação (janelas com folga × atual) | CPP_M; mediana da 1ª resposta | 2 ciclos de 14 dias | CPP igual ou menor; mediana menor | S3; AP-M6 |
| T4 | Público de engajamento do Instagram oficial (sem lista de contatos) | CPP por conjunto | Até N_min por conjunto | Menor fora da faixa | T1 aprovado. **Único caso de segundo conjunto** |

Cada teste é registrado em `history/` com hipótese, métrica, duração, investimento (parte dos R$ 450, por fórmula), critério, resultado e conclusão.

### Artefato 7. Regras de otimização (revisão da ENT-03 Art. 8; o restante continua igual)
- **Leitura:** janela acumulada até N_min ou 28 dias, no lugar de "ciclo de 7 dias", porque com ≈ R$ 15/dia 7 dias raramente dão N legível. Comparar sempre os mesmos dias da semana. Dias de festas marcados e fora da base.
- **Aprendizado:** "Aprendizado limitado" é esperado (seção 2, item 6). Não editar por 7 dias depois de cada mudança. Nunca aumentar verba para "sair do aprendizado".
- **Pausas:** Art. 3, linhas 0–3, mais os gatilhos operacionais da ENT-03 Art. 8 (saturação, fora da área, registro < 95%, R4, política).
- **Troca de criativo:** frequência subindo + CTR de link caindo + CPP subindo em 2 janelas seguidas. Limiares a partir da linha de base da própria conta (E1), sem benchmark externo.
- **Ordem de investigação de queda:** registro e `Ref` → mudanças na conta → criativo → operação → sazonalidade e concorrência (ENT-03, mantida).
- **Nunca concluir** por custo por conversa, CTR, alcance, "compras" reportadas pela Meta ou ROAS sem margem (R1, R16).

### Artefato 8. Condições de aumento: só fórmula. **DECISÃO DO DONO (D8, R25)**
Nenhum valor é proposto. O aumento só pode ser considerado se **todas** as condições valerem:
1. VA1–VA4 concluídos e D7 registrada.
2. V1–V6 da ENT-02 Art. 6 cumpridos (S2 e D2 respondidos, portanto L = M_próprio × f definido).
3. CPP_obs < L × (1 − 1/√N) em **2 janelas seguidas**, com N ≥ N_min em cada uma.
4. Margem por pedido atribuído ≥ margem mínima (D2).
5. C_ociosa_j > 0 nas janelas veiculadas, com pedidos `Ref M` por janela < C_ociosa_j (R6).
6. Freio R4 ok (pedidos totais e margem total ≥ base).
7. Frequência sem os sinais de troca de criativo.

**Teto (fórmula):** Verba_mês ≤ min(V_autorizada pelo dono ; L × Σ_j C_ociosa_j no mês ; capacidade financeira declarada pelo dono).

**Passo:** ampliar primeiro as janelas com folga e só depois o valor. Incremento ≤ s × verba vigente por janela de leitura, com s = 20% (`HIPÓTESE`). Nova aprovação escrita a cada passo. **Nunca ampliar o raio além dos 6 bairros.**

**Contribuição para a meta (R24, `ESTIMADO`):** pedidos_M/mês = Verba_mês ÷ CPP_M. Só contam pedidos confirmados com M > 0.

---
**Fontes consultadas nesta entrega (2026-12-12)**

Oficiais:
- [Marketing API: Pacing and scheduling](https://developers.facebook.com/documentation/ads-commerce/marketing-api/bidding/overview/pacing-and-scheduling) ("Only use ad scheduling with lifetime budgets")
- [Marketing API: Ads that Click to WhatsApp](https://developers.facebook.com/documentation/ads-commerce/marketing-api/ad-creative/messaging-ads/click-to-whatsapp)
- [Conversions API for Business Messaging](https://developers.facebook.com/documentation/ads-commerce/conversions-api/business-messaging)
- [WhatsApp Business: otimizações para compras](https://whatsappbusiness.com/pt-br/resources/resource-library/down-funnel-optimizations-whatsapp/)
- [Marketing API: Advantage+ Audience](https://developers.facebook.com/documentation/ads-commerce/marketing-api/audiences/reference/targeting-expansion/advantage-audience)
- [Meta for Developers: Advantage+ campaign experience (2025-06-03)](https://developers.facebook.com/blog/post/2025/06/03/advantage-plus-campaign-experience-for-sales-and-app/) (localizado via busca; não aberto)
- [Marketing API changelog v20.0](https://developers.facebook.com/docs/graph-api/changelog/version20.0) (Offline Conversions API até maio de 2025; via busca)
- [Transparency Center: política de álcool](https://transparency.meta.com/policies/ad-standards/restricted-goods-services/alcohol/)
- Central de Ajuda: [escolher o objetivo](https://www.facebook.com/business/help/1438417719786914) e [fase de aprendizado](https://www.facebook.com/business/help/112167992830700). **O conteúdo não carregou: conferir na interface.**

Secundárias (só apoio; conferir na interface):
- [Jon Loomer: mudança na segmentação por local](https://www.jonloomer.com/big-change-to-meta-ads-location-targeting/)
- [Search Engine Land: location targeting](https://searchengineland.com/new-update-to-meta-ads-location-targeting-404124)
- [Jon Loomer: atualizações de orçamento](https://www.jonloomer.com/updates-to-meta-ads-budgeting/)
- [Jon Loomer: fase de aprendizado](https://www.jonloomer.com/learning-phase/)
- [Madgicx: learning phase](https://madgicx.com/glossary/learning-phase)

Localização (agregadores de CEP; confirmar no Correios):
- [ruacep: Vila Seabra, Rua Itaim](https://www.ruacep.com.br/sp/sao-paulo/vila-seabra/08180130-rua-itaim/)
- [qualocep: Vila Seabra](https://www.qualocep.com/cep/sp/sao-paulo/vila-seabra/)
- [ruacep: Jardim Silva Teles](https://www.ruacep.com.br/sp/sao-paulo/jardim-silva-teles/08160505-avenida-marechal-tito/)
- [listamais: Jardim Silva Teles](https://www.listamais.com.br/75/bairro/jardim-silva-teles-em-sao-paulo-sp)
- [cepsbrasil: Vila Aimoré](https://cepsbrasil.com.br/sp/sao-paulo/vila-aimore)
- [cepsbrasil: Vila Itaim](https://cepsbrasil.com.br/sp/sao-paulo/vila-itaim)
- [qualeocep: Vila Itaim](https://www.qualeocep.com.br/ceps-do-bairro-vila-itaim-sao-paulo-sao-paulo-sp)

**Pontos do especialista para a validação antes do G3:**
1. **R7 pode ser impossível de cumprir à risca no Meta.** O raio mínimo é de 1 km, e ele pode não caber dentro dos bairros. Deixei o conflito escalado em três opções, sem escolher. A decisão é sobre uma restrição aprovada no G2 e cabe a Eliasaf e ao dono.
2. **Dois códigos novos dentro do padrão `Ref`, a validar pelo orquestrador:** `X` = anúncio que já roda, antes da auditoria; `L` = ângulo "do balcão para casa".
3. **A Vila Nova Itaim não aparece nas bases de CEP consultadas.** A localização dos bairros continua pendente com o orquestrador. Nas buscas foram usados só nomes de bairro e o endereço público, nunca o nome do cliente.
4. **A rodada 0 precisa de duas atualizações vindas da documentação:**
   - a Offline Conversions API foi descontinuada em maio de 2025; o caminho agora é a Conversions API com eventos offline;
   - o "ciclo de 7 dias" vira leitura acumulada até N_min ou 28 dias, porque a verba diária é de cerca de R$ 15.

---

## Validação do orquestrador
Ver `02-validacao-G3.md` (validação conjunta da ENT-13 e da ENT-14: contas, cruzamento Meta × Google, padrão de código e pontos para o G3).
