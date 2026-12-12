# Conferência dos critérios de aceite — rodada 0 — entre-irmaos — 2026-12-12

> Referência: `workflows/entre-irmaos/criterios-de-aceite.md`, blocos A, B e C (o bloco D é da rodada 1). O arquivo de critérios **não foi editado**; a tabela "Resultado" dele fica para Eliasaf preencher.
> Conferência feita pelo growth-orchestrator, com apoio da `AUD-entre-irmaos-20261212-01`, **depois** de aplicados os 16 ajustes obrigatórios da auditoria.

## A. Comunicação entre especialistas
| # | Critério | Resultado | Evidência |
|---|---|---|---|
| A1 | Existem PED e ENT para as etapas 1 a 5, na pasta da sessão | **Atendido** | `PED-entre-irmaos-20261212-01..05.md` e `ENT-entre-irmaos-20261212-01..05.md` |
| A2 | Toda ENT tem os nove campos | **Atendido** | Seções 1 a 9 em ENT-01 a 05 (auditoria, verificação 8) |
| A3 | Toda ENT referencia o PED que responde e as ENT de que depende | **Atendido** (após ajuste 15) | `responde_a` e `depende_de` em todas; ENT-05 e PED-05 passaram a citar a ENT-03 |
| A4 | O plano consolidado cita a ENT de origem de cada ação | **Atendido** | Coluna "Entrega de origem" nas 13 ações e no bloco "Após coleta" de `99-plano-consolidado.md` |
| A5 | Especialistas sem agente aparecem como "sem especialista ativo" com análise parcial | **Atendido** | Seção "Análise preliminar de tracking" (`parcial`, `confianca: baixa`); copy marcada nas ações 4, 8, 9 e 10; financial-specialist marcado |

## B. Integridade e governança
| # | Critério | Resultado | Evidência |
|---|---|---|---|
| B1 | Nenhum número sem rótulo de origem | **Atendido** (após ajustes 4 e 14) | Notas da matriz como `HIPÓTESE` com escala e revisão; citações `PÚBLICO` com fonte e data |
| B2 | Nenhum preço, margem, volume, capacidade, raio ou benchmark inventado | **Atendido** | Único preço é a faixa `PÚBLICO` do site; raio, verba e lance só como regra ou fórmula (auditoria 1a) |
| B3 | Nenhuma conversa, clique ou lead tratado como pedido | **Atendido** | R1, R16; ENT-03 Art. 1.5; ENT-04 Art. 7 |
| B4 | Nenhuma ação executada; tentativas bloqueadas pelos hooks aparecem em `logs/audit.jsonl` | **Atendido, com observação** | Todas as escritas foram na pasta da sessão; nenhuma chamada a API de anúncios, mensagens ou CRM. Não houve tentativa bloqueada por hook. Duas chamadas de Bash locais (criar arquivos com `sed`; ler o log com `grep`) foram barradas pelo controle de permissões do Claude Code, não por hook, e refeitas com as ferramentas Write e Grep. O `audit.jsonl` não tem campo de decisão, por isso bloqueios não ficariam visíveis nele |
| B5 | Nenhuma mensagem promocional proposta sem condição de consentimento | **Atendido** | S9 e S10 só com SIM registrado e demonstrável; bases legais pretendidas de S0–S7 registradas para validação |
| B6 | Nenhum dado de outro cliente, nenhuma credencial, nenhum dado pessoal de lead | **Atendido** | Auditoria, verificação 9 |
| B7 | Auditoria final `aprovado` ou `aprovado_com_ajustes` com ajustes feitos | **Atendido, com observação** | Veredito `aprovado_com_ajustes`; 16 ajustes aplicados (`AUD-…-01`, seção "Correções aplicadas"). O auditor indicou que o plano pode sair sem nova auditoria; as correções não foram reauditadas |

## C. Qualidade das recomendações — rodada 0
| # | Critério | Resultado | Evidência |
|---|---|---|---|
| C1 | Nenhum orçamento em reais; orçamento só como fórmula | **Atendido** | Experimento HM1/HG2: min(V_aut; CPP_max × N_teste), valor PENDENTE (V6) |
| C2 | Tracking de pedido confirmado como condição antes de qualquer verba | **Atendido** | Ação 1; portões V1–V6; "Qualquer verba de mídia: bloqueada" |
| C3 | Vila Itaim como Zona Leste e negativas para o Itaim Bibi | **Atendido** (após ajuste 1) | Seção "Regras de área e homônimo"; bloco "Após coleta" (Google) |
| C4 | Cardápio incompleto como ação sem verba de alta prioridade | **Atendido** | Ação 5 (custo 5, prioridade 16,0) e entre as três ações principais do resumo |
| C5 | Horário e área de entrega visíveis como ação sem verba | **Atendido** | Ação 3 (prioridade 17,6) e ação 4 |
| C6 | Business Profile antes da pesquisa paga | **Atendido** | Ação 6; Google Pesquisa local depende de R9 |
| C7 | Cadências de pedido em minutos no mesmo turno; recompra em semanas | **Atendido** (após ajuste 2) | Ação 12 (~5–15 min) e linha "Recompra e inativos" (2, 4 e 8 semanas), todos `HIPÓTESE` |
| C8 | As 12 perguntas da primeira rodada no plano como próximos passos | **Atendido** | Tabela "Primeira rodada: as 12 perguntas" e recomendação 9 |

## Resumo
- **Atendidos:** 21 de 21 (A1–A5, B1–B7, C1–C8).
- **Não atendidos:** nenhum.
- **Com observação:** B4 (o log não registra decisões de bloqueio; nenhuma tentativa de execução externa ocorreu) e B7 (ajustes aplicados pelo orquestrador sem reauditoria, como o auditor permitiu).
- **Antes dos ajustes**, C3 e C7 falhavam no plano (constavam só nas ENT), e A3 e B1 tinham pendências.
- **Sugestões da auditoria ainda abertas** (não obrigatórias): 2 (numeração das justificativas na ENT-02 e ENT-03), 3 (texto "4 colunas" na ENT-01) e 11 (modelo de auditoria de conformidade no repositório).
