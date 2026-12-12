---
tipo: PEDIDO
id: PED-entre-irmaos-20261212-15
modelo: workflows/entre-irmaos/pedidos/PED-05.md (adaptado para a rodada 1)
rodada: 1
cliente: entre-irmaos
especialista: followup-specialist
etapa_metodologia: [9, 10, 11]
nivel_de_acao_maximo: preparar_alteracao   # só como documento; nenhuma mensagem é enviada ou agendada
prazo_relativo: nesta_sessao
depende_de: [ENT-entre-irmaos-20261212-12, ENT-entre-irmaos-20261212-13, ENT-entre-irmaos-20261212-14, ENT-entre-irmaos-20261212-11, ENT-entre-irmaos-20261212-05]
---

## Pergunta
Que fluxos levam o cliente do balcão ao delivery com consentimento (H7), aumentam a conversão de conversa em pedido confirmado no mesmo turno e preparam a recompra só com consentimento demonstrável, sem sobrecarregar a única atendente?

## Contexto
- Estratégia aprovada no G2 (ENT-12, briefing E5 no Artefato 9). Planos de mídia aprovados no G3 como rascunhos condicionados (ENT-13 Meta, ENT-14 Google).
- **Condições aprovadas (G1, G2, G3; Eliasaf, 2026-12-12):**
  - Nada é executado pelo PGI; toda alteração é decisão do dono (D7).
  - Verba de mídia mantida (R$ 450 Meta + R$ 150 Google), sem aumento.
  - **Chatbot: só como desejo de fase futura**, sem ferramenta, fornecedor ou integração (R20). Trabalhar com o app WhatsApp Business. Não recomendar nem comparar ferramentas.
  - Tabela única de janelas de veiculação depois da S3; período de festas (24/12–01/01) fora da base de leitura.
- **O que chega da mídia (G3):**
  - Conversas de anúncio Meta chegam com mensagem pré-preenchida terminada em `Ref: M-{PEÇA}` (ex.: `M-X1`, `M-V1`, `M-L1`). Cliques do Google chegam com `Ref: G-{PEÇA}` só se o site levar o código ao WhatsApp; senão, origem declarada. Links do Perfil: `P-1`.
  - **O caixa copia o código exatamente como chega, sem abreviar** (`M-P1` ≠ `P-1`). Um pedido tem uma única origem paga.
  - O cliente pode apagar o texto pré-preenchido: aí vale "como nos conheceu" (DECLARADO, separado; R17).
  - Pedido de fora dos 6 bairros que chegar por anúncio é recusado com educação e conta como sinal de revisão da geografia (G3, item 2).
- **Sugestão do Google à E5 (ENT-14):** convite a avaliar no Perfil incluído no material do balcão (`Q-2`), visível a todos os clientes, sem incentivo e sem filtro.
- Base da rodada 0: ENT-05 (`clients/entre-irmaos/history/2026-12-12-homologacao/ENT-entre-irmaos-20261212-05.md`), com situações S0–S7 e bases legais pretendidas. Revise o que muda e cite o que continua igual.

## Dados fornecidos
| Dado | Valor | Origem | Fonte |
|---|---|---|---|
| Atendimento | Uma atendente responde a maior parte das conversas (leitura `HIPÓTESE`); pode acumular o balcão no pico | DECLARADO / HIPÓTESE | Dono, via Eliasaf, 2026-12-12 (resp. 10) |
| Desejo de chatbot | Fase futura; nenhuma ferramenta agora | DECLARADO | Idem (resp. 10); R20 |
| Canais | Balcão é o maior canal; ~30 pedidos de delivery por WhatsApp/site ("por mês" HIPÓTESE); iFood há ~1 mês | DECLARADO / HIPÓTESE | Idem (resp. 2 e 6) |
| Área | Vila Itaim, Jardim Romano, Vila Nova Itaim, Vila Seabra, Jardim Silva Teles, Vila Aymoré (grafias do dono) | DECLARADO | Idem (resp. 6) |
| Taxa de entrega por faixa | Sem dado | — | S2 |
| Horários, dias, entregadores | Sem dado | — | S3 |
| Base de contatos | Dono guarda contatos de quem já pediu; diz que autorizaram, **sem prova** (quando, como, para quê) | DECLARADO (sem prova) | Idem (resp. 11); R12 |
| Ofertas | 10 hambúrgueres, R$ 25,90 a R$ 52,90, preços do site; nenhum desconto, combo ou frete grátis autorizado | PÚBLICO / DECLARADO | Site 2026-12-12; R10 |
| Capacidade de cozinha | Até 100 pedidos/h, a confirmar | DECLARADO | Idem (resp. 5) |
| Ferramenta do WhatsApp | App WhatsApp Business (provável; confirmar no print P11 da S5) | HIPÓTESE | ENT-13 Art. 2 |
| Margem por pedido próprio, 1 lanche | ≥ 5,90 a ≤ 32,90, antes de embalagem, entrega e taxa | ESTIMADO | ENT-12 Art. 3 |
| Materiais com código | `Q-1` = cartão na embalagem do delivery; `Q-2` = material do balcão | — | ENT-12 Art. 9; G2 |

Arquivos de apoio: ENT-12, ENT-13, ENT-14, ENT-11, ENT-05 (rodada 0), `clients/entre-irmaos/SALES.md`, `clients/entre-irmaos/OPEN-QUESTIONS.md`, `niches/hamburgueria/followup.md`.

## Lacunas conhecidas
S2 (taxa), S3 (horários, atendentes, pico do balcão), S7 (base: onde, formato, prova de consentimento), S9 (como o pedido é confirmado e registrado), tempos de preparo e entrega, mais vendidos (S4). Siga sem elas: intervalos e exemplos como `HIPÓTESE`; campos `{taxa}` e `{horário}` a preencher.

## Escopo
- Incluir:
  - (a) Fluxo balcão → delivery: convite no caixa, registro de consentimento **separado da compra**, material `Q-2` (com o convite a avaliar no Perfil, visível a todos), sem incentivo de preço (R22).
  - (b) Primeira resposta com os 6 bairros já, campos de taxa e horário a preencher, e resposta educada para fora da área.
  - (c) Retomadas no mesmo turno (conversa sem pedido, pedido não finalizado), com limite de toques e **suspensas em janela sem folga de atendimento** (R6).
  - (d) "Como nos conheceu" e o momento de registrar `Ref`/origem, com a regra de copiar o código exatamente.
  - (e) Pós-entrega a todos os pedidos do canal próprio, sem filtro, incluindo o pedido de avaliação no Perfil.
  - (f) Base antiga: nenhuma mensagem, nem pedido de consentimento, até S7 e validação da base legal (R12).
  - (g) Recompra e inativos só como estrutura (gatilhos, intervalos `HIPÓTESE`, encerramento), sem texto promocional final.
  - (h) Carga estimada por pedido em minutos de atendimento, como fórmula, para a checagem de capacidade (C_ociosa).
  - Mapa de situações com base legal, regras de encerramento e descadastro, métricas.
  - Restrições R1, R5, R6, R10, R12, R14, R18–R20, R22–R24 da ENT-12 Art. 8. Tracking e copy **sem especialista ativo** (R23).
- **Métrica que decide:** conversão conversa → pedido confirmado; pedidos de delivery com origem balcão (`Q-2`); consentimentos registrados. Mediana da 1ª resposta é apoio.
- Fora do escopo: enviar ou agendar mensagens; escolher, comparar ou recomendar ferramenta de chatbot ou automação; textos promocionais antes de S7; dados pessoais de clientes (exemplos só com códigos).

## Formato esperado
ENTREGA no protocolo, com os artefatos da Skill `intelligent-followup`: mapa de situações, cadências em minutos (mesmo turno) e semanas (recompra), mensagens prontas com contexto, objetivo, abordagem e CTA, regras de consentimento e encerramento, métricas. Toda alteração preparada (ex.: etiquetas e respostas rápidas no WhatsApp Business, coluna no registro do caixa) traz onde, antes → depois, motivo com a ENT de origem, risco, como desfazer, indicador e data de verificação. Documentação oficial citada com data de consulta. Ao fim, liste o que o dono precisa aprovar no G4 (textos e gatilhos). Id da entrega: `ENT-entre-irmaos-20261212-15`, `responde_a: PED-entre-irmaos-20261212-15`.
