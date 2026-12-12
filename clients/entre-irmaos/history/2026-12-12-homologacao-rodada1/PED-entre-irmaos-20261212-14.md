---
tipo: PEDIDO
id: PED-entre-irmaos-20261212-14
modelo: workflows/entre-irmaos/pedidos/PED-04.md (adaptado para a rodada 1)
rodada: 1
cliente: entre-irmaos
especialista: google-ads-specialist
etapa_metodologia: [4, 6, 7]
nivel_de_acao_maximo: preparar_alteracao   # sempre como documento; nada é executado na conta nem no Perfil
prazo_relativo: nesta_sessao
depende_de: [ENT-entre-irmaos-20261212-12, ENT-entre-irmaos-20261212-11, ENT-entre-irmaos-20261212-04]
---

## Pergunta
Qual a sequência Business Profile → avaliação dos R$ 150/mês que já rodam no Google que capta a demanda de quem quer pedir agora nos 6 bairros declarados, com custo por pedido confirmado ≤ CPP_max_próprio e sem gastar com buscas do Itaim Bibi ou sem intenção? O que recomendar ao dono sobre a verba atual?

## Contexto
- Estratégia aprovada no G2 (ENT-12). Restrição obrigatória: R9 (Business Profile completo antes de ampliar ou otimizar a pesquisa paga).
- **Condições aprovadas (G1 e G2, Eliasaf, 2026-12-12):**
  - Recomendar ao dono manter os R$ 150/mês sem aumento enquanto VA1–VA4 rodam.
  - Correções e pausas saem só como recomendação para decisão do dono (D7).
  - Aumento só condicionado à medição e rotulado "DECISÃO DO DONO" (D8, R25), com teto em fórmula.
  - Nada é executado pelo PGI.
- O Perfil não foi verificado; o site linka o endereço no Maps. "Vila Nova Itaim" também contém "Itaim" e entra nos termos protegidos (R8). Com R$ 150/mês, o N de pedidos será pequeno: vale a leitura 1/√N do 99-plano.
- **Não há exportação da conta** (S5 pendente): auditoria como checklist e lista de prints.
- Base: ENT-04 da rodada 0 (checklist de 20 itens do Perfil, negativas bloco I e termos protegidos I-bis). Revise o que muda e cite o que continua igual.

## Dados fornecidos
| Dado | Valor | Origem | Fonte |
|---|---|---|---|
| Investimento atual no Google | R$ 150/mês; tipo de campanha, termos, geografia e resultados desconhecidos | DECLARADO | Dono, via Eliasaf, 2026-12-12 (resposta 8) |
| Área de entrega | Vila Itaim, Jardim Romano, Vila Nova Itaim, Vila Seabra, Jardim Silva Teles, Vila Aymoré; taxa por faixa sem dado | DECLARADO | Idem (resposta 6 + esclarecimento) |
| Localização dos bairros | Jardim Romano na divisa Itaim Paulista/Jardim Helena; demais inconclusivos | PÚBLICO (parcial) | ENT-12 §3; consulta 2026-12-12 |
| Endereço | Rua Cachoeira Mangaval, 454, Vila Itaim, Zona Leste | PÚBLICO | Site, 2026-12-12 |
| Homônimo | Buscas "Itaim" + hamburgueria trouxeram só o Itaim Bibi | PÚBLICO | ENT-04 rodada 0, WebSearch 2026-12-12 |
| Modelo da loja | Balcão é o maior canal (há atendimento no endereço); delivery por WhatsApp/site e iFood | DECLARADO | Idem (resposta 2) |
| Pedidos de delivery WhatsApp/site | ~30 ("por mês" HIPÓTESE) | DECLARADO / HIPÓTESE | Idem (respostas 2 e 6) |
| CPP_max_próprio (f = 1), pedido de 1 lanche | ~R$ 5,90 a ≤ R$ 32,90, antes de embalagem, entrega e taxa | ESTIMADO | ENT-12 Art. 3 |
| Capacidade | Até 100 pedidos/h (a confirmar); dias e horários sem dado | DECLARADO | Idem (resposta 5) |
| Ofertas autorizadas | 10 hambúrgueres a preços do site; preço em anúncio só se o dono confirmar que está vigente | PÚBLICO / DECLARADO | Site; R10 |
| Acesso | Dono aceita dar acesso de leitura (HIPÓTESE); nesta fase, exportações e prints | DECLARADO | Idem (resposta 9) |

## Lacunas conhecidas
S5 (exportação e tipo de campanha), S3 (horários), S6 (quem administra Perfil e conta), estado do Perfil, conversão configurada, D2 (f). Siga sem elas. Orçamento só como fórmula.

## Escopo
- Incluir:
  - (a) checklist do Business Profile atualizado: área de serviço = 6 bairros, balcão/retirada (resposta 2 indica atendimento no endereço; confirmar P-G1), `Ref P-1`;
  - (b) checklist VA1 para a conta: tipo de campanha (se for PMax ou campanha inteligente, avaliar e recomendar ao dono), opção de local "Presença", relatório de termos de pesquisa, negativas do bloco I e termos protegidos (incluindo vila nova itaim), conversões configuradas, programação;
  - (c) regra de decisão manter / corrigir / pausar como recomendação ao dono (D7), com N pequeno e faixa inconclusiva;
  - (d) `Ref G-{PEÇA}` e como o pedido confirmado vira conversão (tracking sem especialista ativo);
  - (e) reconfiguração **dentro do valor atual**, se indicada: intenções, palavras-chave de referência com a área declarada (termos de bairro só depois da checagem de homônimos), geografia, programação condicionada a S3;
  - (f) testes;
  - (g) aumento só em fórmula, rotulado "DECISÃO DO DONO".
  - Restrições R1–R3, R5–R10, R16, R17, R19, R23–R25 da ENT-12 Art. 8.
- Fora do escopo: executar ou alterar contas e Perfil; valores novos em reais; lista final de lances.

## Formato esperado
ENTREGA no protocolo, com os artefatos da Skill `google-ads`. Toda alteração preparada traz onde, antes → depois (antes = "a verificar na S5" quando desconhecido), motivo com a ENT de origem, risco, como desfazer, indicador e data de verificação. Documentação oficial do Google citada com data de consulta. Id da entrega: `ENT-entre-irmaos-20261212-14`, `responde_a: PED-entre-irmaos-20261212-14`.
