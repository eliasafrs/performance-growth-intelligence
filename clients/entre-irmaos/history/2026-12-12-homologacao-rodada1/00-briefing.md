# Briefing da sessão — entre-irmaos — 2026-12-12 — homologação (rodada 1)

- **Pedido original:** "Execute a rodada 1 da homologação do piloto Entre Irmãos, descrita em workflows/entre-irmaos/homologacao.md e workflows/entre-irmaos/README.md. [...] E0 primeiro: registrar as respostas do dono [...] Depois do E0, faça o E1 (diagnóstico) e pare no G1." (Eliasaf, 2026-12-12)
- **Pergunta de negócio:** O que limita hoje os pedidos de delivery confirmados da Entre Irmãos, e em que condições é possível chegar a **5 vezes a linha de base em 3 meses** com margem positiva por pedido e dentro da capacidade? **Métrica principal:** pedidos de delivery confirmados por mês e por canal (WhatsApp/site, iFood), contados no caixa. **Métrica de controle:** margem por pedido por canal. **Prazo:** 3 meses (prazo da pergunta 12, `HIPÓTESE`).
- **Cliente / nicho:** Entre Irmãos Burguers (`entre-irmaos`) / hamburgueria (`niches/hamburgueria/`).
- **Período de análise:** o último mês, só com números declarados de forma aproximada. Não há registro de pedidos nem exportação de mídia. Período sugerido quando houver registro: 4 semanas completas.
- **Modo:** análise e recomendação. Nível de ação máximo dos especialistas: preparar alteração (como documento). Nada executado fora do repositório. Sessão não interativa: parada em cada portão.
- **Ponto de partida:** plano consolidado e auditoria da rodada 0 (`../2026-12-12-homologacao/99-plano-consolidado.md`, `AUD-entre-irmaos-20261212-01.md`, `01-portoes.md`).
- **Numeração desta rodada:** PED/ENT `-11` a `-15` correspondem aos pedidos `PED-01` a `PED-05` de `workflows/entre-irmaos/pedidos/`. Os números `-01` a `-05` pertencem à rodada 0.

## E0: estado do perfil depois das respostas do dono
- As 12 respostas foram registradas em `OPEN-QUESTIONS.md` (texto literal e leitura) e distribuídas em `PROFILE`, `BUSINESS`, `SALES`, `MARKETING`, `TRACKING`, `GOALS` e `SOURCES`, com origem `DECLARADO` e fonte "dono, via Eliasaf, 2026-12-12".
- **Status: `em_onboarding`** (Skill `client-onboarding`). Completude crítica 6 de 9 (3 com ressalva); 0 dados `CONFIRMADO`; 5 lacunas bloqueantes.
- **Respostas parciais ou ambíguas:** 1, 2, 4, 5, 6, 7, 8, 9, 10 e 11. As leituras viraram `HIPÓTESE`, e as dúvidas viraram as perguntas S1 a S12 em `OPEN-QUESTIONS.md`.
- **Site conferido de novo (2026-12-12):** os 10 hambúrgueres não mudaram. As abas Combos, Porções, Bebidas e Sobremesas continuam vazias, e a aba Adicionais não foi localizada. Horário, área, taxa e pagamento seguem sem publicação.
- **Desejo para fase futura:** chatbot no WhatsApp, sem ferramenta nem integração agora.

## Funil atual (delivery; funil do nicho)
| Etapa | Volume | Origem | Taxa para a próxima |
|---|---|---|---|
| Investimento em mídia | R$ 600/mês (Meta 450 + Google 150) | DECLARADO (soma ESTIMADO) | — |
| Descoberta (Meta, Google, iFood, Maps, Instagram, balcão) | sem dado | — | sem dado |
| Conversa iniciada no WhatsApp / visita ao site | sem dado | — | sem dado |
| Pedido de delivery confirmado: WhatsApp/site | ~30/mês | DECLARADO; "por mês" é HIPÓTESE | — |
| Pedido de delivery confirmado: iFood | sem dado (1º mês) | — | — |
| Entregue | sem dado | — | sem dado |
| Recompra | sem dado (base existe; consentimento sem prova) | DECLARADO | sem dado |
| Fora do delivery: balcão | "a maior parte" dos pedidos, sem número | DECLARADO | — |

Capacidade declarada: até 100 pedidos/hora (`DECLARADO`, a confirmar). Margem: só a fórmula e a faixa (`BUSINESS.md`).

## Gargalo
- **Hipótese principal:** demanda de delivery baixa, ou seja, poucos pedidos chegando e convertendo no delivery. A capacidade não é o limite e o iFood não domina · evidência: **provável** (dados declarados; detalhe em ENT-11).
- **Refutadas com os dados declarados:** H5, "dependência do iFood" (o iFood está no 1º mês e o balcão é o maior canal). Capacidade da cozinha como limite: refutada provisoriamente, falta confirmar entregadores e atendimento.
- **Pontos cegos:** todas as etapas entre descoberta e pedido; resultado da mídia atual; ticket; margem real; recompra.

## Lacunas
| Dado | Bloqueante ou limitante | Quem fornece |
|---|---|---|
| Pedidos/mês por canal; confirmar se os 30 são por mês (S1) | Bloqueante (linha de base da meta) | Dono |
| Custos por pedido e taxa de entrega (S2) | Bloqueante (margem, custo por pedido máximo) | Dono |
| Dias, horários, entregadores, atendentes; o que os 100/h incluem (S3) | Bloqueante (capacidade real, programação) | Dono |
| Exportações e configuração da mídia atual (S5) | Bloqueante para decisões sobre a verba atual | Dono |
| Ticket médio por canal | Bloqueante (medir com registro de pedidos) | Equipe da loja |
| Itens além dos hambúrgueres (S4) | Limitante | Dono |
| Quem administra os ativos (S6) | Limitante | Dono |
| Prova de consentimento (S7) | Limitante (recompra) | Dono |
| Meta inclui iFood? prazo (S8) | Limitante | Dono |

## Especialistas acionados
| Ordem | Agente | Pergunta | Depende de | Disponível? |
|---|---|---|---|---|
| 1 | growth-orchestrator (Skill growth-diagnosis) | PED-11: o que limita os pedidos de delivery confirmados com margem; o gargalo da rodada 0 se confirma? | — | Sim |
| 2 | marketing-strategist | PED-12: estratégia e restrições para 5x delivery com margem | ENT-11 + G1 | Sim |
| 3a | meta-ads-specialist | PED-13: Meta medindo pedido confirmado; o que fazer com os R$ 450/mês atuais | ENT-12 + G2 | Sim |
| 3b | google-ads-specialist | PED-14: Business Profile e pesquisa local na área declarada; os R$ 150/mês atuais | ENT-12 + G2 | Sim |
| 4 | followup-specialist | PED-15: cadências no mesmo turno; recompra só com consentimento provado | ENT-12, ENT-14 + G3 | Sim |
| 5 | quality-auditor | Auditoria do plano consolidado e das entregas | 99-plano | Sim |
| — | tracking-specialist | Registro do pedido confirmado e medição da verba atual | — | **Não (Fase 2)**: análise parcial do orquestrador, "sem especialista ativo" |
| — | copywriting-specialist | Textos | — | **Não (Fase 2)** |
| — | financial-specialist | Margem e custo por pedido máximo | — | **Não (Fase 3)**: fórmula e faixa |

## Portões
G1 (após ENT-11) · G2 (após ENT-12) · G3 (após ENT-13 e ENT-14) · G4 (após ENT-15) · G5 (após auditoria). Aprovador na homologação: Eliasaf. Registro em `01-portoes.md`.
