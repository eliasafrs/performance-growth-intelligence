---
tipo: PEDIDO
id: PED-entre-irmaos-20261212-03
cliente: entre-irmaos
especialista: meta-ads-specialist
etapa_metodologia: [4, 6, 7]
nivel_de_acao_maximo: preparar_alteracao
prazo_relativo: nesta_sessao
depende_de: [ENT-entre-irmaos-20261212-02]
---

## Pergunta
Que plano de Meta Ads leva pedidos ao canal próprio da Entre Irmãos medindo pedido confirmado, dentro do raio de entrega e da capacidade, e o que precisa existir antes de qualquer verba?

## Contexto
Estratégia e restrições em ENT-02, aprovada no portão G2 por Eliasaf em 2026-12-12 (restrições R1 a R19, portões de verba V1 a V6, briefing E3 no Artefato 9). O pedido fecha no WhatsApp, então a venda só vira evento se alguém registrar o pedido confirmado. Não se sabe se há pixel, Conversions API ou conta de anúncios.

## Dados fornecidos
ENT-02, `clients/entre-irmaos/` (`MARKETING.md`, `TRACKING.md`), `niches/hamburgueria/acquisition.md`.

## Lacunas conhecidas
Raio, horários, margem, capacidade, existência da conta e do pixel, Instagram oficial. Orçamento só como fórmula.

## Escopo
- Incluir: mensuração necessária e evento interino com risco, estrutura (canal próprio, WhatsApp, remarketing/recompra), segmentação condicionada, lógica de orçamento, briefings de criativo com os nove elementos, testes, regras de otimização.
- Fora do escopo: executar ou alterar qualquer coisa na conta.

## Formato esperado
ENTREGA com os artefatos da Skill `meta-ads`.

<!-- Origem: workflows/entre-irmaos/pedidos/PED-03.md, com {AAAAMMDD} = 20261212. -->
