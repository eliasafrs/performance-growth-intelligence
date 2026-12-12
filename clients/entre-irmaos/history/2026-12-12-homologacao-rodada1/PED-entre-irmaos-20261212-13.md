---
tipo: PEDIDO
id: PED-entre-irmaos-20261212-13
modelo: workflows/entre-irmaos/pedidos/PED-03.md (adaptado para a rodada 1)
rodada: 1
cliente: entre-irmaos
especialista: meta-ads-specialist
etapa_metodologia: [4, 6, 7]
nivel_de_acao_maximo: preparar_alteracao   # sempre como documento; nada é executado na conta
prazo_relativo: nesta_sessao
depende_de: [ENT-entre-irmaos-20261212-12, ENT-entre-irmaos-20261212-11, ENT-entre-irmaos-20261212-03]
---

## Pergunta
O que verificar e recomendar ao dono sobre os R$ 450/mês que já rodam no Meta, e que configuração leva pedidos de delivery ao canal próprio (WhatsApp/site) medindo pedido confirmado, só nos 6 bairros declarados, dentro da capacidade, com custo por pedido confirmado ≤ CPP_max_próprio?

## Contexto
- Estratégia aprovada no G2 (ENT-12): gargalo de demanda de delivery. Alavancas: balcão → delivery (H7), fricção no canal próprio (H1) e verba atual sem medição (H6). O iFood fica como descoberta, sem mídia.
- **Condições aprovadas (G1 e G2, Eliasaf, 2026-12-12):**
  - Recomendar ao dono manter os R$ 450/mês sem aumento enquanto VA1–VA4 rodam.
  - Correções de configuração ou pausas de partes com desperdício evidente saem só como recomendação para decisão do dono (D7).
  - Qualquer aumento sai condicionado à medição de pedido confirmado e rotulado "DECISÃO DO DONO" (D8, R25), com teto só em fórmula.
  - Nada é executado pelo PGI.
- O pedido fecha no WhatsApp: o resultado só existe com `Ref M-{PEÇA}` registrado no caixa (padrão único do 99-plano da rodada 0).
- **Não há exportação da conta** (S5 pendente). Sem ela, a auditoria sai como checklist do que verificar e lista de prints a pedir ao dono.
- Base: ENT-03 da rodada 0. Revise o que os dados novos mudam e cite o que continua igual.

## Dados fornecidos
| Dado | Valor | Origem | Fonte |
|---|---|---|---|
| Investimento atual no Meta | R$ 450/mês; objetivo, destino, públicos, criativos e resultados desconhecidos | DECLARADO | Dono, via Eliasaf, 2026-12-12 (resposta 8) |
| Área de entrega | Vila Itaim, Jardim Romano, Vila Nova Itaim, Vila Seabra, Jardim Silva Teles, Vila Aymoré | DECLARADO | Idem (resposta 6) |
| Localização dos bairros | Jardim Romano na divisa Itaim Paulista/Jardim Helena; demais inconclusivos | PÚBLICO (parcial) | ENT-12 §3; consulta 2026-12-12 |
| Endereço | Rua Cachoeira Mangaval, 454, Vila Itaim, Zona Leste | PÚBLICO | Site, 2026-12-12 |
| Pedidos de delivery WhatsApp/site | ~30 ("por mês" HIPÓTESE) | DECLARADO / HIPÓTESE | Idem (respostas 2 e 6) |
| CPP_max_próprio (f = 1), pedido de 1 lanche | ~R$ 5,90 a ≤ R$ 32,90, antes de embalagem, entrega e taxa; f = D2 | ESTIMADO | ENT-12 Art. 3 |
| Empate da verba atual (Meta + Google) | 600 ÷ M_próprio pedidos/mês; para o Meta sozinho: 450 ÷ M_próprio | ESTIMADO | ENT-12 Art. 3 |
| Capacidade | Até 100 pedidos/h (a confirmar); entregadores, atendimento, dias e horários abertos | DECLARADO | Idem (resposta 5) |
| Atendimento | Uma atendente responde a maior parte | DECLARADO / HIPÓTESE | Idem (resposta 10) |
| Instagram oficial | @entreirmaosburguers.oficial | DECLARADO | Idem (resposta 1) |
| Ofertas autorizadas | 10 hambúrgueres a preços do site; nenhum desconto, combo ou preço novo | PÚBLICO / DECLARADO | Site; resposta 7; R10 |
| Base de contatos | Consentimento sem prova → não usar como público personalizado | DECLARADO | Idem (resposta 11); R12 |

## Lacunas conhecidas
S5 (exportação e configuração da conta), S3 (horários, entregadores, atendentes), S2 (custos → margem), S6 (quem administra), existência de pixel/dataset, D2 (f). Siga sem elas. Orçamento só como fórmula, nenhum valor novo em reais.

## Escopo
- Incluir:
  - (a) checklist VA1 para a exportação S5 e lista de prints a pedir ao dono;
  - (b) regra de decisão manter / corrigir configuração / pausar parte, por CPP confirmado × CPP_max com N_min e faixa inconclusiva, como recomendação ao dono (D7);
  - (c) marcação `Ref M-{PEÇA}` e mensuração interina com o risco de cada evento;
  - (d) reconfiguração **dentro do valor atual**, se a auditoria indicar: estrutura, segmentação nos 6 bairros por raio inscrito ou pinos, programação condicionada a S3 e C_ociosa;
  - (e) ângulos e briefings de criativo com os nove elementos, sem oferta, incluindo "já conhece do balcão? peça em casa" (copy sem especialista ativo; sem texto final obrigatório);
  - (f) testes e regras de otimização;
  - (g) condições de aumento só em fórmula, rotuladas "DECISÃO DO DONO".
  - Restrições R1–R8, R10–R13, R15–R20, R22–R25 da ENT-12 Art. 8.
- Fora do escopo: executar ou alterar qualquer coisa na conta; valores novos de verba em reais; mídia para a loja do iFood (R11); segmentação por religião (R13).

## Formato esperado
ENTREGA no protocolo (nove campos + lacunas, dependências, aprovações, artefatos), com os artefatos da Skill `meta-ads`. Toda alteração preparada traz onde, antes → depois (antes = "a verificar na S5" quando desconhecido), motivo com a ENT de origem, risco, como desfazer, indicador e data de verificação. Id da entrega: `ENT-entre-irmaos-20261212-13`, `responde_a: PED-entre-irmaos-20261212-13`.
