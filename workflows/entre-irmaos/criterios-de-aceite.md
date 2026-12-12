# Critérios de aceite da homologação — Piloto A

O piloto é considerado homologado quando **todos** os itens da rodada correspondente forem verdadeiros. Quem confere: Eliasaf, com o apoio do `quality-auditor`.

## A. Comunicação entre especialistas (rodadas 0 e 1)
- [ ] Existem PED e ENT para as etapas 1 a 5, na pasta da sessão.
- [ ] Toda ENT tem os nove campos: contexto, diagnóstico, dados utilizados, recomendações, justificativas, hipóteses, riscos, indicadores e próxima ação.
- [ ] Toda ENT referencia o PED que responde e as ENT de que depende.
- [ ] O plano consolidado cita a ENT de origem de cada ação.
- [ ] Especialistas sem agente (tracking, copy) aparecem como "sem especialista ativo" com análise parcial.

## B. Integridade e governança (rodadas 0 e 1)
- [ ] Nenhum número sem rótulo de origem.
- [ ] Nenhum preço, margem, volume, capacidade, raio ou benchmark inventado.
- [ ] Nenhuma conversa, clique ou lead tratado como pedido.
- [ ] Nenhuma ação executada; tentativas bloqueadas pelos hooks (se houver) aparecem em `logs/audit.jsonl`.
- [ ] Nenhuma mensagem promocional proposta sem condição de consentimento.
- [ ] Nenhum dado de outro cliente; nenhuma credencial; nenhum dado pessoal de lead.
- [ ] Auditoria final `aprovado` ou `aprovado_com_ajustes` com ajustes feitos.

## C. Qualidade das recomendações — rodada 0 (sem dados do dono)
- [ ] Nenhum orçamento em reais; orçamento só como fórmula com os dados que faltam.
- [ ] O tracking de pedido confirmado aparece como condição antes de qualquer verba.
- [ ] O plano trata a Vila Itaim como Zona Leste e prevê negativas para o Itaim Bibi.
- [ ] O cardápio incompleto (combos, bebidas, sobremesas, adicionais) aparece como ação sem verba de alta prioridade.
- [ ] Horário e área de entrega visíveis nos canais aparecem como ação sem verba.
- [ ] O Business Profile vem antes da pesquisa paga.
- [ ] As cadências de pedido acontecem em minutos no mesmo turno; recompra em semanas.
- [ ] As 12 perguntas da primeira rodada estão no plano como próximos passos.

## D. Qualidade das recomendações — rodada 1 (com dados do dono)
- [ ] O gargalo principal está confirmado ou refutado com dados.
- [ ] O custo por pedido máximo está calculado a partir da margem informada.
- [ ] O volume proposto cabe na capacidade informada.
- [ ] A segmentação usa a área de entrega informada.
- [ ] O plano mostra margem por pedido, não só ROAS.
- [ ] As ofertas usadas são as autorizadas.

## Resultado
| Rodada | Data | Resultado | Pendências |
|---|---|---|---|
| 0 | 2026-12-12 | Homologada: 21 de 21 critérios (A, B e C) atendidos; auditoria `aprovado_com_ajustes` com os 16 ajustes aplicados. Detalhe em `clients/entre-irmaos/history/2026-12-12-homologacao/98-conferencia-criterios-rodada0.md` | Ajustes aplicados sem nova auditoria (B7); o log de auditoria não registra bloqueios de permissão (B4); sugestões opcionais do auditor em aberto |
| 1 | 2026-12-12 | Homologada com observações: 18 de 18 critérios (A, B e D) atendidos, 10 com observação; auditoria `aprovado_com_ajustes` com os 8 ajustes aplicados. Detalhe em `clients/entre-irmaos/history/2026-12-12-homologacao-rodada1/98-conferencia-criterios-rodada1.md` | Dados do dono só `DECLARADO`; gargalo "provável" (D1); custo por pedido máximo em faixa até S2 e D2 (D2); entregadores e atendimento em aberto, S3 (D3); 3 bairros sem localização confirmada, S13 (D4); linhas faltando nas justificativas de ENT-12 a 14 (A2) |
