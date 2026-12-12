---
tipo: PEDIDO
id: PED-entre-irmaos-{AAAAMMDD}-05
cliente: entre-irmaos
especialista: followup-specialist
etapa_metodologia: [9, 10, 11]
nivel_de_acao_maximo: preparar_alteracao
prazo_relativo: nesta_sessao
depende_de: [ENT-entre-irmaos-{AAAAMMDD}-02, ENT-entre-irmaos-{AAAAMMDD}-04]
---

## Pergunta
Que cadências de follow-up no WhatsApp recuperam pedidos no mesmo turno e aumentam a recompra da Entre Irmãos, respeitando consentimento, e como o pós-venda gera avaliações reais para o Google?

## Contexto
Estratégia em ENT-02 e checklist do Business Profile em ENT-04. Compra de impulso: decisão em minutos. Não se sabe se o WhatsApp é app comum, Business ou API, quem responde, nem se há base com consentimento.

## Dados fornecidos
ENT-02, ENT-04, `clients/entre-irmaos/SALES.md`, `niches/hamburgueria/followup.md`.

## Lacunas conhecidas
Ferramenta do WhatsApp, horário, tempos de preparo e entrega, consentimento, ofertas autorizadas, mais vendidos. Intervalos e exemplos ficam como hipótese.

## Escopo
- Incluir: mapa de situações com base legal, cadências (mesmo turno e recompra), mensagens prontas com variações, regras de encerramento, métricas.
- Fora do escopo: enviar ou agendar mensagens.

## Formato esperado
ENTREGA com os artefatos da Skill `intelligent-followup`.
