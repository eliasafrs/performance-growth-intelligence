# Conferência dos critérios de aceite: rodada 1 (blocos A, B e D)

Data: 2026-12-12 · Conferido pelo orquestrador com o quality-auditor (`97-auditoria-E7.md`) · `workflows/entre-irmaos/criterios-de-aceite.md` **lido e não editado**. A linha "1" da tabela de resultado fica para Eliasaf preencher.

**Placar: 18 de 18 atendidos, 10 deles com observação. Nenhum não atendido.**

## A. Comunicação entre especialistas
| Item | Resultado | Evidência |
|---|---|---|
| A1. PED e ENT das etapas 1 a 5 na pasta | Atendido | PED/ENT -11 a -15 (equivalem a PED-01 a 05; mapeamento em `00-briefing.md`) |
| A2. Nove campos em toda ENT | Atendido com observação | As 5 ENT têm as seções 1 a 9. Faltam algumas linhas na seção 5 (justificativas): ENT-12 rec. 8; ENT-13 rec. 4, 11, 12; ENT-14 rec. 3, 9 |
| A3. ENT cita o PED que responde e as ENT de que depende | Atendido | `responde_a` e `depende_de` nas 5 ENT |
| A4. Plano cita a ENT de origem de cada ação | Atendido | Coluna de origem na matriz (14 linhas), em "Após coleta de dados" e nos experimentos. AP-G15 corrigida (ajuste 6) |
| A5. Especialistas sem agente marcados, com análise parcial | Atendido | Tracking, copy, financeiro, CRO/analytics, CRM/vendas e competitor-research (ajuste 5), no plano e nas ENT |

## B. Integridade e governança
| Item | Resultado | Evidência |
|---|---|---|
| B1. Nenhum número sem rótulo | Atendido com observação | Rotulados depois dos ajustes 3, 4 e 7. A ENT-12 mantém as colunas de sensibilidade f = 0,5/0,25, rotuladas "ilustrativo" (f é D2); o auditor aceitou |
| B2. Nenhum preço, margem, volume, capacidade, raio ou benchmark inventado | Atendido com observação | Preços `PÚBLICO` (site); R$ 20, 30%, 100/h, área e verba `DECLARADO`; raio de 1 km `PÚBLICO`. Os exemplos com entrada inventada foram removidos (G4 e ajuste 7). Notação "≈ 32,90" corrigida no plano; nas ENT, só como sugestão |
| B3. Nenhuma conversa, clique ou lead tratado como pedido | Atendido | R1 e R16 em todo o plano. Conversas, cliques, ligações, rotas e "compras" das plataformas são só apoio |
| B4. Nenhuma ação executada; tentativas bloqueadas no log | Atendido com observação | Nenhuma ação externa. `logs/audit.jsonl` tem 242 entradas desta sessão e nenhum campo de bloqueio. Duas tentativas de Bash com python pediram permissão e não rodaram; o log não distingue esse caso (mesma pendência da rodada 0) |
| B5. Nenhuma mensagem promocional sem condição de consentimento | Atendido | S9/S10 só com SIM v2; base antiga parada (R12); S7 por legítimo interesse, base legal a validar pelo responsável |
| B6. Nenhum dado de outro cliente, credencial ou dado pessoal de lead | Atendido | Busca do auditor sem achados. Prints vão a `data/imports/`, com dados borrados |
| B7. Auditoria final aprovada, ou aprovada com ajustes feitos | Atendido com observação | `aprovado_com_ajustes`, com os 8 ajustes obrigatórios aplicados (`97-auditoria-E7.md`). Sem reauditoria, que o auditor declarou dispensável |

## D. Qualidade das recomendações, rodada 1
| Item | Resultado | Evidência |
|---|---|---|
| D1. Gargalo confirmado ou refutado com dados | Atendido com observação | H5 refutada e capacidade da cozinha refutada provisoriamente com dados `DECLARADO`. O gargalo principal (demanda de delivery) está como **provável**, porque não há dado `CONFIRMADO`; a confirmação vem pela planilha de turno e pela S1 (ENT-11) |
| D2. CPP máximo calculado a partir da margem informada | Atendido com observação | CPP_max = M × f; faixa de 5,90 a 32,90 por pedido de um lanche, a partir do custo de R$ 20 declarado e dos preços do site (ENT-12 Art. 3). O valor fechado depende de S2 e D2 |
| D3. Volume cabe na capacidade informada | Atendido com observação | Meta ≈ 5 pedidos/dia contra 100/h declarados; R6 com C_ociosa e semáforo; nenhuma verba nova. Entregadores e atendimento seguem em aberto (S3) |
| D4. Segmentação usa a área informada | Atendido com observação | Só os 6 bairros (R7, AP-M2, AP-G2, AP-G6). Só Vila Itaim e Jardim Romano estão localizados; Vila Nova Itaim não foi achada (S13). A exceção (b) à R7 no Meta foi aprovada no G3 e registrada |
| D5. Margem por pedido, não só ROAS | Atendido | Tabela de margem por canal no plano; indicador de margem por pedido; R16 |
| D6. Só ofertas autorizadas | Atendido | Os 10 hambúrgueres a preço do site, com vigência a confirmar; nada de desconto, combo, frete grátis ou urgência (R10) |

## Pendências que não impedem os critérios
- Respostas do dono: S1–S13, P-G1, P11, D1–D8.
- Validação das bases legais pelo responsável.
- Sugestões opcionais do auditor (`97-auditoria-E7.md`).
- B4: o log não distingue pedidos de permissão (governança, fora de `clients/`).
