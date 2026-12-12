# Briefing da sessão — entre-irmaos — 2026-12-12 — homologação (rodada 0)

- **Pedido original:** "Execute o fluxo de homologação do piloto Entre Irmãos descrito em workflows/entre-irmaos/homologacao.md, rodada 0. Cliente: entre-irmaos. [...] Pare em cada portão (G1 a G5) [...] Modo análise e recomendação [...] No fim, passe o plano pelo quality-auditor e confira criterios-de-aceite.md."
- **Pergunta de negócio:** Em que etapa do funil está o maior limitador de **pedidos confirmados com margem** no canal próprio (site + WhatsApp) da Entre Irmãos, e qual plano condicionado (sem verba e sem metas numéricas) aumenta esses pedidos sem perder volume total? Métrica principal: pedidos confirmados pelo caixa por canal e margem por pedido. Prazo: definido pelo dono (pergunta 12).
- **Cliente / nicho:** Entre Irmãos Burguers (`entre-irmaos`) / hamburgueria (`niches/hamburgueria/`).
- **Período de análise:** não há período: nenhum dado de pedidos foi fornecido. Rodada 0 roda só com perfil público (site, consultado em 2026-12-12). Período sugerido para a rodada 1: últimos 30 dias completos.
- **Modo:** análise e recomendação. Nível de ação máximo dos especialistas: preparar alteração (como documento). Nada executado fora do repositório.

## Estado do perfil (E0)
- `PROFILE.md` com `status: em_onboarding`; 1 de 9 campos críticos preenchidos; 0 dados `CONFIRMADO`; 7 lacunas bloqueantes · fonte: `clients/entre-irmaos/PROFILE.md`.
- Pelo processo padrão, campos críticos pendentes exigiriam onboarding antes. **Exceção prevista no fluxo:** a rodada 0 existe justamente para rodar sem dados do dono e homologar a comunicação entre agentes; o resultado obrigatoriamente sai como plano **condicionado**.

## Funil atual (funil do nicho, `niches/hamburgueria/sales-funnel.md`)
| Etapa | Volume | Origem | Taxa para a próxima |
|---|---|---|---|
| Descoberta (anúncio, Maps, Instagram, iFood) | sem dado | — | sem dado |
| Visita ao site / conversa no WhatsApp | sem dado | — | sem dado |
| Cardápio visto | sem dado | — | sem dado |
| Itens adicionados (carrinho do site) | sem dado | — | sem dado |
| Pedido enviado no WhatsApp | sem dado | — | sem dado |
| Pedido confirmado / pago | sem dado | — | sem dado |
| Entregue | sem dado | — | sem dado |
| Recompra | sem dado | — | sem dado |

Fatos de contexto disponíveis (todos `PÚBLICO`, site entreirmaosburguer.com.br, 2026-12-12): 10 hambúrgueres de R$ 25,90 a R$ 52,90; abas de combos, porções, bebidas, sobremesas e adicionais vazias; horário e área de entrega não publicados; seção de avaliações "em breve"; carrinho do site finaliza no WhatsApp; loja no iFood citada; dois Instagrams em circulação; localização Vila Itaim (Zona Leste), homônimo do Itaim Bibi.

## Gargalo
- **Hipótese principal:** fricção entre descoberta e pedido no canal próprio (cardápio incompleto + horário/área ocultos obrigam uma conversa extra antes de cada pedido) · evidência: **hipótese** (detalhe e priorização em ENT-01).
- **Pontos cegos:** todas as etapas do funil; em especial mensuração (não se sabe se existe pixel, GA4, registro de pedido confirmado) e mix de canais (iFood × próprio).

## Lacunas
| Dado | Bloqueante ou limitante | Quem fornece |
|---|---|---|
| Pedidos por mês e por canal (P2) | Bloqueante | Dono |
| Ticket médio por canal (P3) | Bloqueante | Dono |
| Margem por pedido (P4) | Bloqueante (qualquer verba) | Dono |
| Capacidade no pico, dias e horários (P5) | Bloqueante (escala e programação) | Dono |
| Bairros atendidos e taxa por faixa (P6) | Bloqueante (segmentação) | Dono |
| Processo de pedido no WhatsApp e quem responde (P10) | Bloqueante (funil) | Dono |
| Meta dos próximos 3 meses (P12) | Bloqueante (prioridade) | Dono |
| Instagram oficial (P1) | Limitante | Dono |
| Combos, bebidas, sobremesas e adicionais (P7) | Limitante | Dono |
| Histórico de anúncios (P8) e acessos de leitura (P9) | Limitante | Dono |
| Base de clientes e consentimento (P11) | Limitante (recompra) | Dono |

## Especialistas acionados
| Ordem | Agente | Pergunta | Depende de | Disponível? |
|---|---|---|---|---|
| 1 | growth-orchestrator (Skill growth-diagnosis) | PED-01: onde está o maior limitador e quais dados faltam | — | Sim |
| 2 | marketing-strategist | PED-02: estratégia e restrições para o canal próprio | ENT-01 | Sim |
| 3a | meta-ads-specialist | PED-03: plano de Meta medindo pedido confirmado | ENT-02 | Sim |
| 3b | google-ads-specialist | PED-04: Business Profile e pesquisa local | ENT-02 | Sim |
| 4 | followup-specialist | PED-05: cadências no mesmo turno e recompra | ENT-02, ENT-04 | Sim |
| 5 | quality-auditor | Auditoria do plano consolidado e entregas | 99-plano | Sim |
| — | tracking-specialist | Mensuração de pedido confirmado | — | **Não (Fase 2)**: análise parcial pelo orquestrador, "sem especialista ativo" |
| — | copywriting-specialist | Textos de anúncio e mensagens | — | **Não (Fase 2)**: os especialistas de mídia e follow-up escrevem textos de referência |
| — | financial-specialist | Custo por pedido máximo | — | **Não (Fase 3)**: só fórmula |

## Portões
G1 (após ENT-01) · G2 (após ENT-02) · G3 (após ENT-03 e ENT-04) · G4 (após ENT-05) · G5 (após auditoria). Aprovador na homologação: Eliasaf.
