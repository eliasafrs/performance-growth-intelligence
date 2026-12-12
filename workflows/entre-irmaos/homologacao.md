# Fluxo de homologação — etapas

```text
growth-orchestrator
  E0 Preparação (perfil, nicho, lacunas)
  E1 Diagnóstico ............ growth-orchestrator + Skill growth-diagnosis  ─► G1
  E2 Estratégia ............. marketing-strategist   (PED-02)              ─► G2
  E3 Meta Ads ............... meta-ads-specialist    (PED-03) ┐ podem rodar
  E4 Google local ........... google-ads-specialist  (PED-04) ┘ em paralelo ─► G3
  E5 Follow-up .............. followup-specialist    (PED-05)              ─► G4
  E6 Consolidação ........... growth-orchestrator                          
  E7 Auditoria .............. quality-auditor                              ─► G5
```

O orquestrador só passa à etapa seguinte quando o portão anterior está aprovado. Na homologação, quem aprova os portões é Eliasaf; no uso real, Eliasaf com o dono da loja.

## E0 — Preparação
- **Entrada:** `clients/entre-irmaos/`, `niches/hamburgueria/`.
- **Faz:** confere o perfil, lista lacunas bloqueantes, abre a pasta da sessão em `history/`, escreve `00-briefing.md` (`templates/session-briefing.md`).
- **Saída:** briefing com funil (mesmo vazio), gargalos como hipóteses e lacunas.

## E1 — Diagnóstico (PED-01, executado pelo próprio orquestrador)
- **Skill:** `growth-diagnosis`.
- **Faz:** monta o funil do nicho com o que se sabe, classifica cada etapa (com dado, sem dado, ponto cego), prioriza as hipóteses de gargalo do perfil (canal iFood, conversas sem retomada, ticket sem combos, pouca visibilidade local) e define o plano de investigação.
- **Saída:** `ENT-01` no protocolo.
- **Portão G1:** fatos confirmados e gargalo priorizado (na rodada 0: hipóteses priorizadas e lista de dados a coletar).

## E2 — Estratégia (PED-02 → marketing-strategist)
- **Entrada:** ENT-01 aprovado, perfil, nicho.
- **Saída:** `ENT-02` com tese, mapa de canais, estratégia local, metas (ou fórmulas), restrições e briefings para E3, E4 e E5.
- **Portão G2:** estratégia e restrições aprovadas.

## E3 — Meta Ads (PED-03 → meta-ads-specialist)
- **Entrada:** ENT-02 (restrições e briefing de Meta).
- **Saída:** `ENT-03` com mensuração necessária, estrutura, lógica de orçamento, briefings de criativo, testes e regras.

## E4 — Google local (PED-04 → google-ads-specialist)
- **Entrada:** ENT-02 (restrições e briefing de Google).
- **Saída:** `ENT-04` com checklist do Business Profile, intenções, palavras-chave, negativas (incluindo Itaim Bibi), geografia, programação, lances e conversões.
- **Portão G3:** planos de mídia aprovados, com a condição de que o tracking esteja medindo pedido com valor antes de qualquer verba.

## E5 — Follow-up (PED-05 → followup-specialist)
- **Entrada:** ENT-02 e ENT-04 (o pós-venda alimenta as avaliações do Google).
- **Saída:** `ENT-05` com mapa de situações, cadências em minutos (mesmo turno) e semanas (recompra), mensagens prontas e regras de consentimento.
- **Portão G4:** textos e gatilhos aprovados pelo dono da loja (na homologação, por Eliasaf).

## E6 — Consolidação
- **Faz:** aplica a checagem cruzada (escala × capacidade, ROAS × margem, oferta × autorização, rastreado × confirmado, comunicação × consentimento), resolve conflitos, prioriza pela matriz e escreve `99-plano-consolidado.md` (`templates/strategic-plan.md`).
- **Conflitos esperados:** Meta e Google pedindo verba sem tracking; follow-up dependente de consentimento desconhecido; combos recomendados sem margem conhecida.

## E7 — Auditoria
- **Faz:** `quality-auditor` audita o plano consolidado e as entregas.
- **Portão G5:** auditoria `aprovado` ou `aprovado_com_ajustes` corrigido, e conferência de `criterios-de-aceite.md`.

## Apoio sem etapa própria
Tracking e copy ainda não têm agentes (Fase 2). Quando uma entrega depender deles, o orquestrador registra a análise preliminar como `parcial`, `confianca: baixa`, "sem especialista ativo".
