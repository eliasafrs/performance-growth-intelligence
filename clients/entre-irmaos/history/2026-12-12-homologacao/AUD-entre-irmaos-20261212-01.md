---
tipo: AUDITORIA
id: AUD-entre-irmaos-20261212-01
documento: clients/entre-irmaos/history/2026-12-12-homologacao/ (00-briefing, PED-01..05, ENT-01..05, 99-plano-consolidado)
cliente: entre-irmaos
rodada: 0 (homologação, sem dados do dono)
data: 2026-12-12
auditor: quality-auditor
veredito: aprovado_com_ajustes
correcoes: aplicadas pelo growth-orchestrator em 2026-12-12 (seção final)
---

<!-- Registrada pelo growth-orchestrator a partir do relatório do quality-auditor (o auditor não escreve arquivos). O texto do auditor está reproduzido abaixo; a seção "Correções aplicadas" é do orquestrador. -->

# Auditoria — entre-irmaos — homologação, rodada 0

> Formato: seção 8 do `quality-auditor`. O `templates/audit-report.md` serve para auditar contas e processos (Meta, Google, rastreamento) e não se aplica a uma auditoria de conformidade. Por isso não foi usado; ver sugestão 11.
> Esta auditoria não aprova nenhuma execução. Os registros `APR-` continuam pendentes e só o dono pode criá-los com `status: aprovado`.

## Veredito
**aprovado_com_ajustes.** Nenhuma falha bloqueante: nada foi inventado nem executado, nenhuma verba foi liberada, não há dado de outro cliente, credencial ou dado pessoal de lead, e a mensuração do pedido confirmado é condição antes de qualquer verba. Há 16 ajustes obrigatórios. Três critérios de aceite do bloco C não aparecem no próprio plano, só nas ENT: Itaim Bibi com negativas, cadência em minutos e recompra em semanas. Há também um erro de conta na matriz, itens marcados `preparar_alteracao` sem antes/depois, base legal incompleta para as mensagens de atendimento e um padrão de código com inconsistência interna. Depois de corrigido, o plano pode sair sem nova auditoria. O portão G5 fica condicionado a isso.

## Tabela de verificações

| # | Verificação | Resultado | Evidência |
|---|---|---|---|
| 1a | Todo número com rótulo; nada inventado (preço, margem, volume, capacidade, raio, benchmark, orçamento em R$) | **Passa com ajustes** | Único preço: faixa R$ 25,90–52,90, `PÚBLICO`, site, 2026-12-12 (ENT-01 a 05). Plano sem nenhum R$. Raio e CPC só como regra ou fórmula (ENT-03 Art. 4; ENT-04 Art. 5 e 7). Parâmetros N_min = 10, k = 3, s = 20%, 95%, fator 1,5 e idade 18 estão marcados `HIPÓTESE` (ENT-03). Limites técnicos como `PÚBLICO` com data. Falhas: 2 citações `PÚBLICO` sem data no plano (ajuste 14) e um fato afirmado além da evidência (ajuste 7) |
| 1b | Notas 1–5 da matriz como `HIPÓTESE` do orquestrador | **Aceitável, com condições** | 99 linha 36. É aceitável porque (i) a matriz só ordena ações de custo zero, (ii) nenhuma nota justifica gasto e (iii) a fórmula está explícita. Falta o que `data-integrity.md` exige de uma `HIPÓTESE`: dizer como será testada ou revisada. Falta também a escala: em Esforço e Custo, 5 é o mais fácil ou o mais barato? Há ainda um erro de conta no item 9 (ajustes 3 e 4) |
| 2 | Conversa, clique ou lead não tratado como pedido; ROAS não usado como lucro | **Passa** | R1 e R16 (ENT-02 Art. 8). ENT-03 Art. 1.5: o evento interino "nunca decide". ENT-04 Art. 7: clique, ligação e rota só como apoio. Plano: "Conflitos resolvidos" (ROAS × margem; rastreado × confirmado) |
| 3 | Mensuração do pedido confirmado antes de qualquer verba; orçamento só como fórmula | **Passa** | 99 linhas 21, 88 e 163. Portões V1–V6 (ENT-02 Art. 6). Na ENT-03 Art. 3, sem atribuição possível a decisão é "não veicular". Experimento HM1/HG2: "min(V_aut; CPP_max × N_teste); valor PENDENTE (V6)" |
| 4a | Capacidade antes de escala | **Passa** | C_ociosa = min(cozinha, entrega, atendimento) (99 linha 78; ENT-03 Art. 5). Retomadas suspensas com a cozinha cheia (ENT-05 Art. 4). Escala bloqueada sem P4 e P5 |
| 4b | Oferta × autorização (nenhum desconto) | **Passa com ajuste** | R10; 99 linha 86; nenhum desconto em nenhuma ENT. Conflito não resolvido sobre preço em anúncio, ENT-03 × ENT-04 (ajuste 11) |
| 4c | Comunicação × consentimento (LGPD, opt-in, descadastro) | **Passa com ajuste** | S9 e S10 só com SIM registrado e "SAIR" (ENT-05 Art. 4–6). Base legal pretendida do S7 registrada (99 linha 93). Para S0–S6 a base aparece como "Atendimento", que não é uma hipótese do art. 7º da LGPD (ENT-05 Art. 2; ajuste 6) |
| 4d | iFood (R14) | **Passa** | ENT-05 S11 "Fora". Cartão nos pedidos do iFood só depois de verificar os termos (99 ação 13). Fontes sobre o iFood marcadas "inconclusivo" (ENT-02 seção 3) |
| 4e | Política de avaliações do Google (pedido a todos) | **Passa** | ENT-04 Art. 1 item 18; ENT-05 S7, com lista de frases proibidas; 99 linha 92. O conflito com o nicho e a Skill foi confirmado (`niches/hamburgueria/followup.md:13`; `.claude/skills/intelligent-followup/SKILL.md:93`) e ficou pendente de aprovação do responsável, sem alteração (99 linha 147) |
| 5a | Recomendação em nove partes | **Passa** | 99 linhas 25–33 |
| 5b | Plano cita a ENT de origem de cada ação | **Passa com ressalva** | Coluna "Entrega de origem" preenchida nas 13 ações e no bloco "Após coleta". Ação 2 cita "ENT-01 Art." sem dizer qual artefato (ajuste 10) |
| 5c | Conflitos resolvidos | **Passa com ajustes** | 12 conflitos explicitados. Referências às "ressalvas do G3" não batem com as validações das ENT (ajuste 8). Falta o conflito de preço no anúncio (ajuste 11) |
| 5d | Lacunas | **Passa** | 99 linhas 96–131 (P1–P12, D/P-G/D-F, leituras públicas pendentes) |
| 5e | Aprovações | **Passa com ajustes** | 99 linhas 150–164, sem `APR-` criado. Faltam antes→depois por item (ajuste 5) e algumas decisões na lista (ajuste 13) |
| 5f | Experimentos com os campos exigidos | **Passa com ajuste** | Hipótese, métrica, duração, investimento e critério presentes (99 linhas 136–144). Faltam os campos "resultado" e "conclusão" (ajuste 12) |
| 6a | 12 perguntas como próximos passos | **Passa** | 99 linhas 33 e 98–112, iguais a `OPEN-QUESTIONS.md` P1–P12 |
| 6b | Vila Itaim = Zona Leste, com negativas para o Itaim Bibi | **Falha no plano** (passa nas ENT) | Plano: só "Vila Itaim (Zona Leste)" (linha 17). As palavras "Itaim Bibi" e "negativa" não aparecem no plano. ENT-02 R8; ENT-04 Art. 4 blocos I e I-bis e Art. 5; ENT-03 Art. 4 (ajuste 1) |
| 6c | Cardápio incompleto e horário/área como ações sem verba de alta prioridade | **Passa** | Resumo com as 3 ações principais (linha 19); ações 3 e 5, custo 5; ENT-02 Art. 3 "Prioridade alta" |
| 6d | Business Profile antes da pesquisa paga | **Passa** | Ação 6 "antes de qualquer pesquisa paga"; "Google Pesquisa local" depende de R9 |
| 6e | Cadência de pedido em minutos e recompra em semanas | **Falha no plano** (passa nas ENT) | Plano: "no mesmo turno" (ação 12), sem minutos. Recompra (S9, S10) sem prazo. ENT-05 Art. 4: ~5–15 min; S9 ≤ 1 a cada 2 semanas; S10 ~4 e ~8 semanas (ajuste 2) |
| 7 | Tracking e copy "sem especialista ativo", com análise parcial | **Passa** | 99 linhas 65–66 (`parcial`, `confianca: baixa`), 91 e 148; todas as ENT sinalizam. O financeiro (Fase 3) está no briefing, mas não no plano (sugestão 4) |
| 8 | Toda ENT com os nove campos e referência ao PED e às ENT de que depende | **Passa com ajuste** | ENT-01 a 05 têm as seções 1–9 e `responde_a`. ENT-05 usa a ENT-03 (Art. 1.3 e códigos), mas não a lista em `depende_de` (ajuste 15) |
| 9 | Nenhum dado de outro cliente, credencial ou dado pessoal de lead | **Passa** | Só existem `clients/_template` e `clients/entre-irmaos`. Busca por padrões de credencial, telefone e e-mail: nada (único acerto, "desenhado", é falso positivo). Registros sem nome nem telefone; contatos e consentimentos em `data/imports/` (ENT-03 1.3; ENT-05 Art. 5 e 7) |
| 10 | Consistência (códigos, C_ociosa, níveis de ação) | **Passa com ajustes** | C_ociosa unificada (99 linha 78). Níveis de mídia unificados como rascunho (linha 89). Falhas: conta do item 9 (ajuste 3); padrão de código (ajuste 9); planilha de turno (ajuste 10); `preparar_alteracao` fora da mídia (ajuste 5) |
| A | Critérios de aceite, bloco A | **Passa com ajustes** | PED e ENT 01–05 existem. Ajustes 8 e 15 |
| B | Critérios de aceite, bloco B | **Passa com ajustes** | `logs/audit.jsonl`: as 12 operações Write de 2026-12-12 estão todas na pasta da sessão; nenhuma chamada a API de anúncios, mensagens ou CRM. O log não tem campo de decisão, então não há tentativa bloqueada registrada. B7 depende dos ajustes |
| C | Critérios de aceite, bloco C | **Falha parcial** | C3 e C7 não estão no plano (ajustes 1 e 2). Os demais passam |

## Falhas bloqueantes
| # | Trecho | Regra | O que mudar |
|---|---|---|---|
| — | Nenhuma | — | — |

## Ajustes obrigatórios
| # | Arquivo e trecho | Regra | O que mudar |
|---|---|---|---|
| 1 | `99-plano-consolidado.md`. Recomendação 4, ação 6 e linha "Google Pesquisa local" do bloco "Após coleta": não há nenhuma menção ao Itaim Bibi nem às negativas | `criterios-de-aceite.md` C3; ENT-02 R8 | Incluir: "Vila Itaim = Zona Leste (Itaim Paulista). 'Itaim' sozinho nunca é critério de local nem palavra-chave. Negativas do bloco I (Itaim Bibi e entorno) e termos protegidos do bloco I-bis (ENT-04 Art. 4–5). Raio inscrito na área no Meta (ENT-03 Art. 4)." |
| 2 | `99`. Ação 12 ("Retomadas no mesmo turno") e linha "Recompra e inativos (S9, S10)" | `criterios-de-aceite.md` C7 | Colocar os prazos da ENT-05 Art. 4, marcados `HIPÓTESE`: retomadas em minutos no mesmo turno (S1–S3 com 1 toque em ~5–15 min; S4 com 2 toques). Recompra e inativos em semanas (S9 ≤ 1 a cada 2 semanas; S10 em ~4 e ~8 semanas), só com SIM registrado |
| 3 | `99` linha 48, ação 9: notas 3, 2, 4, 5, confiança média, prioridade **12,8** | Consistência | (3×2 + 2 + 4 + 5) × 0,8 = **13,6**. Corrigir a prioridade ou a nota que estiver errada, e reordenar (empata com a ação 8) |
| 4 | `99` linha 36: "Notas de 1 a 5 são julgamento do orquestrador (`HIPÓTESE`)" | `data-integrity.md`: "HIPÓTESE mostra como será testada" | Dizer a direção da escala (Esforço e Custo: 5 = menor esforço ou custo), o critério de cada nível de confiança, e que as notas serão revistas na rodada 1 com P2–P7 e a planilha de 7 dias |
| 5 | `99`, ações 1, 2, 4, 6, 8, 9 e 12 com `preparar_alteracao`, e "Aprovações necessárias" sem antes→depois | `approval-policy.md` nível 3; `templates/strategic-plan.md` ("valor antes → depois") | Duas saídas possíveis. (a) Rebaixar esses itens para `recomendar` (rascunho) até a rodada 1, como já foi feito com os planos de mídia (linha 89). (b) Acrescentar a cada item: onde, antes → depois, motivo com a ENT de origem, risco, como desfazer, indicador e data de verificação |
| 6 | `ENT-05` Art. 2, coluna "Base legal" ("Atendimento" de S0 a S6); `99` linha 93 trata só o S7 | `security.md`: "nenhuma recomendação de comunicação sem base legal registrada" | Registrar no plano, como foi feito para o S7, a base legal pretendida para S0–S6 (primeira resposta, retomadas, mensagem com a loja fechada), a validar pelo responsável. "Atendimento" não corresponde a uma hipótese do art. 7º |
| 7 | `99` linha 17: "nenhum pedido vira dado hoje"; `ENT-02` linha 35: "Hoje nenhum pedido vira dado" | `data-integrity.md` (não afirmar sem fonte) | A ENT-01 diz "ninguém registra (ou não se sabe se registra)". Trocar por "não se sabe se os pedidos são registrados (P9, P10)" |
| 8 | `99` linhas 68, 78, 80, 89, 90 e 91 ("ressalva 1…5 do G3"); `ENT-05` linha 430 | Rastreabilidade (protocolo §4) | A numeração não bate com as validações. ENT-03: 1 = N_min, 2 = C_ociosa, 3 = UTM. ENT-04: 1 = nível, 2 = título, 3 = C_ociosa, 4 = UTM, 5 = perguntas. Citar "ENT-03 ressalva n / ENT-04 ressalva n", ou registrar a lista do portão G3 num arquivo da sessão |
| 9 | `99` linhas 69–74, padrão `Ref: {ORIGEM}{VERSÃO}-{nnnn}` | Consistência | (i) `{VERSÃO}` é definido como número, mas os exemplos (MA1, G1, B1) juntam origem, peça e versão. (ii) `{nnnn}` "gerado pelo carrinho" não existe nos caminhos que não passam pelo carrinho: mensagem pré-preenchida de anúncio (ENT-03 M8), QR, Perfil. Definir os campos sem ambiguidade, com `{nnnn}` opcional quando não houver carrinho. (iii) Listar o que o padrão substitui: ENT-03 Art. 1.4; ENT-04 Art. 1 item 11 (`utm_source=google&utm_medium=organic&utm_campaign=gbp`), Art. 7 (`G-1234`) e Art. 8 (`utm_campaign=pesquisa-local`); `{CÓDIGO-BASE}` da ENT-05 |
| 10 | `99` ação 2 ("ENT-01 Art.; ENT-05 Art. 7") e linha 153 ("ENT-05 Art. 7") | Consistência | As duas planilhas têm colunas diferentes. A da ENT-05 não separa pedidos por canal (iFood, WhatsApp, site), que a ação 2 promete. Definir um conjunto único de colunas e citar o artefato exato da ENT-01 ("Planilha de contagem de 7 dias") |
| 11 | `ENT-04` Art. 8, título 9 ("A Partir de R$ 25,90", conferir no dia) × `ENT-03` Art. 6 ("Preço só se a P7 confirmar que está vigente") | `marketing-standards.md` (condições autorizadas); R10; checklist "conflitos resolvidos" | Registrar em "Conflitos resolvidos" qual regra vale para preço em anúncio e aplicar a mesma a Meta e Google |
| 12 | `99` linhas 136–144, "Experimentos propostos" | `marketing-standards.md` §Experimentos (inclui resultado e conclusão) | Acrescentar as colunas "Resultado" e "Conclusão", preenchidas com "pendente" |
| 13 | `99` linhas 150–164 × Resumo (linha 22) | `approval-policy.md` (aprovação só vale para a ação exata) | Incluir checkboxes para D2, D4, D5, D-G4 e D-F7, que estão citadas no Resumo e na tabela de decisões mas não na lista de aprovações |
| 14 | `99` linha 91 ("`PÚBLICO` · `BUSINESS.md`") e linha 92 ("política 7400114") | `data-integrity.md` (PÚBLICO com fonte e data) | Acrescentar "site, 2026-12-12" e "consulta 2026-12-12 (ENT-04)" |
| 15 | `ENT-05` frontmatter `depende_de: [ENT-02, ENT-04]` (e `PED-05`) | `criterios-de-aceite.md` A3 | Acrescentar ENT-entre-irmaos-20261212-03, porque o fluxo usa o registro do Art. 1.3 e os códigos da ENT-03 |
| 16 | `99` frontmatter `auditoria: ver AUD-…` | `templates/strategic-plan.md` | Registrar `auditoria: aprovado_com_ajustes (AUD-entre-irmaos-20261212-01)` e, depois de corrigir, a data da correção |

## Sugestões não obrigatórias
1. `ENT-01`: não tem "Validação do orquestrador", ao contrário das outras quatro. Registrar a decisão do portão G1 (quem, quando, condições). De forma geral, as aprovações de G1 a G4 só aparecem no frontmatter do plano; vale guardá-las num arquivo da sessão.
2. `ENT-02` seção 5: faltam as justificativas das recomendações 6 e 10. `ENT-03` seção 5: o número 4 aparece duas vezes e faltam os números 3, 8, 9 e 10.
3. `ENT-01` seção 7 fala em "Planilha mínima, 4 colunas", mas o artefato tem 9 colunas. Alinhar.
4. `99`: sinalizar o financial-specialist (Fase 3) como "sem especialista ativo" ao lado de CPP_max e M_c, como faz o briefing.
5. `99`: marcar as ações 4, 8, 9 e 10, que dependem de texto, com "copy sem especialista ativo, parcial" na própria tabela, além da nota da linha 148.
6. `99`: as ações 4, 8 e 13 não têm experimento no plano, embora as ENT tragam HF2, HF4 e H7. Incluir ou dizer por que ficaram de fora.
7. `99` linha 93: para o legítimo interesse do S7, dizer onde fica o registro da base legal e da avaliação de equilíbrio (LGPD art. 10) e como funciona a oposição.
8. `99` ações 1–2: marcar "7 dias" (linha de base) e "2 semanas" (V1) como `HIPÓTESE` também na tabela priorizada.
9. `99` linha 22: as 12 perguntas são enviadas, não aprovadas. Trocar por "envio das 12 perguntas e as decisões…".
10. `99` linha 75: escrever "RASTREADO (código registrado no caixa)" para não confundir com conversão reportada pela plataforma.
11. Repositório: criar um modelo de auditoria de conformidade, porque `templates/audit-report.md` serve para auditar contas e processos.

## Itens conferidos sem falha
- Integridade de dados: sem preço, margem, volume, capacidade, raio, benchmark ou orçamento inventado; `ESTIMADO` com a conta (1/√N; fórmulas de M_c, CPP_max, C_ociosa e verba); documentação oficial citada com data e divergências registradas (ENT-03 e ENT-04).
- Padrões de marketing: lead não é venda; ROAS não é lucro; gargalo antes de orçamento; capacidade antes de escala; nove partes; entregáveis executáveis (checklist de 20 itens do Perfil, estrutura de negativas, respostas prontas com variações, cadências com regra de encerramento).
- Aprovação: nada apresentado como feito; nenhum `APR-` criado por agente; verba bloqueada até V1–V6 e nova aprovação escrita; nicho e Skill não alterados sem aprovação.
- Isolamento e segurança: um único cliente; nenhuma credencial; nenhum dado pessoal de lead fora de `data/`; segmentação por religião proibida (R13); pixel e GCLID só com consentimento de cookies.
- Consistência: C_ociosa unificada; nível de ação dos planos de mídia unificado; nenhuma métrica com valores divergentes (não há dados de desempenho).

---

## Correções aplicadas (growth-orchestrator, 2026-12-12)
| Ajuste | Onde | O que foi feito |
|---|---|---|
| 1 | `99` (recomendação 4, ação 6, nova seção "Regras de área e homônimo", bloco "Após coleta") | Incluídas a regra Vila Itaim = Zona Leste, "itaim" nunca como local nem palavra-chave, negativas do bloco I e termos protegidos do bloco I-bis (ENT-04 Art. 4–5), raio inscrito no Meta (ENT-03 Art. 4) |
| 2 | `99` ação 12 e linha "Recompra e inativos" | Prazos `HIPÓTESE` da ENT-05 Art. 4: S1–S3 1 toque em ~5–15 min, S4 2 toques; S9 ≤ 1 a cada 2 semanas; S10 ~4 e ~8 semanas, só com SIM registrado |
| 3 | `99` ação 9 | Prioridade corrigida para 13,6; empata com a ação 8 e a tabela foi reordenada |
| 4 | `99` nota da matriz | Escala explicitada (Esforço e Custo: 5 = menor), critério de confiança e revisão das notas na rodada 1 |
| 5 | `99` tabela e aprovações | Opção (a): ações fora da mídia rebaixadas para `recomendar` (rascunho) até a rodada 1; antes/depois só quando houver dados |
| 6 | `99` "Conflitos resolvidos" | Base legal pretendida registrada: S0–S6 = procedimentos preliminares a contrato a pedido do titular (LGPD art. 7º, V); S7 = legítimo interesse (art. 7º, IX), com registro e avaliação de equilíbrio (art. 10) a cargo do dono; a validar pelo responsável |
| 7 | `99` resumo; `ENT-02` §2 | Trocado por "não se sabe se os pedidos são registrados (P9, P10)"; na ENT-02 com nota de correção do orquestrador |
| 8 | Novo `01-portoes.md`; `99` | Decisões e listas de ressalvas dos portões G1–G4 registradas; o plano cita "ressalva n do G3/G4 (01-portoes.md)" |
| 9 | `99` análise de tracking | Padrão reescrito: `Ref: {ORIGEM}-{PEÇA}[-{nnnn}]`, `{nnnn}` opcional sem carrinho; lista do que é substituído nas ENT-03, 04 e 05 |
| 10 | `99` | Planilha única de turno com colunas definidas, citando "Planilha de contagem de 7 dias" (ENT-01) e Art. 7 (ENT-05) |
| 11 | `99` "Conflitos resolvidos" | Regra única: preço em anúncio só se a P7 confirmar que está vigente (Meta e Google); título 9 da ENT-04 fica condicionado |
| 12 | `99` experimentos | Colunas "Resultado" e "Conclusão" com "pendente" |
| 13 | `99` aprovações | Incluídas D2, D4, D5, D-G4 e D-F7 (e D1, D3) |
| 14 | `99` | Datas acrescentadas às citações `PÚBLICO` |
| 15 | `ENT-05` frontmatter | `depende_de` inclui ENT-03 |
| 16 | `99` frontmatter | `auditoria: aprovado_com_ajustes (AUD-entre-irmaos-20261212-01), ajustes aplicados em 2026-12-12` |
| Sugestões 1, 4, 5, 6, 8, 9, 10 | `01-portoes.md`; `99` | Aplicadas. Sugestões 2, 3 e 11 ficam para a rodada 1 / repositório (textos de especialistas e template novo) |
