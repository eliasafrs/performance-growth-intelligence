---
tipo: ENTREGA
id: ENT-entre-irmaos-20261212-14
responde_a: PED-entre-irmaos-20261212-14
rodada: 1
cliente: entre-irmaos
especialista: google-ads-specialist (Skill google-ads)
status: parcial          # sem S5 (exportação), S3 (horários), S6, P-G1, D2 e com 3 bairros de localização inconclusiva
confianca: media         # média na sequência e nas regras; baixa em todos os números (0 dados CONFIRMADO de desempenho)
nivel_de_acao: preparar_alteracao   # só como documento; nada executado na conta nem no Perfil
requer_aprovacao: sim
depende_de: [ENT-entre-irmaos-20261212-12, ENT-entre-irmaos-20261212-11, ENT-entre-irmaos-20261212-04]
---

<!-- Registrada pelo growth-orchestrator a partir da resposta do google-ads-specialist (o especialista não escreve arquivos). Texto integral do especialista abaixo; a seção "Validação do orquestrador" no fim é do orquestrador. -->

## Resumo executivo
A ordem é esta: **Perfil primeiro, depois auditar, medir e só então decidir.** Os R$ 150/mês do Google ficam **como estão, sem aumento**, enquanto VA1 a VA4 rodam (recomendação ao dono, D7). A sequência tem quatro passos:
1. **Semana 0, em paralelo.** O dono completa o Business Profile (R9), agora como **empresa híbrida provável**: o balcão indica atendimento no endereço, falta confirmar P-G1. A área de serviço são os 6 bairros declarados. O dono também envia os 14 prints e exportações da lista (Art. 3), e o caixa começa a registrar `Ref: G-…` e `Ref: P-1`.
2. **Semana 1.** Se a VA1 mostrar desperdício que se vê na configuração, recomendo ao dono **corrigir só o que protege**, sem reestruturar. Desperdício desse tipo é: local fora dos 6 bairros, "Presença ou interesse", termos do Itaim Bibi, Display ou parceiros, anúncio com a loja fechada, destino iFood ou preço não confirmado. Se a campanha for **Performance Max ou campanha inteligente** e esses controles não bastarem, a recomendação é pausar essa campanha.
3. **Depois do Perfil completo.** A reconfiguração **dentro do mesmo valor** vira uma campanha de Pesquisa só na rede de Pesquisa, com 2 a 3 grupos de alta intenção, frase e exata, "Presença", IA Max desligada e CPC manual.
4. **Semanas 2 a 8.** Leitura de custo por pedido confirmado (`Ref G` registrado no caixa) contra CPP_max_próprio, com faixa inconclusiva 1/√N.

Com R$ 150/mês, empatar na margem (f = 1) exige de ~4,6 a ~25,4 pedidos/mês vindos do Google (`ESTIMADO`, Art. 6). O N mensal será pequeno, então a maior parte das leituras vai cair em "inconclusivo". Por isso a regra de decisão inclui um **gatilho de zero pedido** e um **teto absoluto** (CPP acima do valor médio do pedido significa prejuízo certo). Qualquer aumento sai só em fórmula, como **DECISÃO DO DONO** (D8, R25).

## 1. Contexto
- **Pergunta (PED-14):** qual sequência, do Business Profile até a avaliação dos R$ 150/mês, capta quem quer pedir agora nos 6 bairros com CPP ≤ CPP_max_próprio, sem gastar com Itaim Bibi ou buscas sem intenção. E o que recomendar ao dono sobre a verba atual.
- **Objetivo de negócio:** pedidos de delivery confirmados = 5 × B (`DECLARADO`), contados só com M > 0 (R24). A métrica de controle é a margem por pedido, não ROAS (R16).
- **Condições do G1/G2 (Eliasaf, 2026-12-12):**
  - Manter os R$ 150 sem aumento enquanto VA1 a VA4 rodam.
  - Correções e pausas são só recomendação ao dono (D7).
  - Aumento, só em fórmula e como DECISÃO DO DONO (D8, R25).
  - O PGI não executa nada.
- **Restrições aplicadas:** R1 a R3, R5 a R10, R16, R17, R19, R23 a R25 (ENT-12, Art. 8). A prioridade obrigatória é R9.
- **Base:** ENT-04 da rodada 0. Continua valendo o que não for citado como alterado abaixo.

## 2. Diagnóstico
Nível de evidência: **hipótese**. Nada da conta foi visto (S5).

**O que muda em relação à ENT-04:**

| Ponto da ENT-04 | Rodada 1 | Motivo |
|---|---|---|
| Fase B só depois de V1 a V6 e com verba nova | **Muda.** A verba já roda (R$ 150). V1 a V6 valem só para verba **nova**. A verba atual passa por VA1 a VA4 | Resposta 8; G1; ENT-12 R2 |
| Art. 1, item 5: tipo de empresa desconhecido | **Muda:** híbrida provável. Balcão é o maior canal, o que indica atendimento no endereço. P-G1 continua para confirmar retirada e consumo no local | Resposta 2 |
| Art. 1, item 7, e Art. 5: área "P6" | **Preenchida:** 6 bairros. Localização de 3 deles inconclusiva | Resposta 6; ENT-12 §3 |
| Art. 4, I-bis: termos protegidos | **Ampliado:** + vila nova itaim, os 6 bairros e a regra "nunca negativar *vila nova* sozinho" | ENT-12 R8 |
| Art. 7: código `Pedido G-1234` | Substituído pelo padrão único `Ref: G-{PEÇA}[-{nnnn}]` (99-plano) | 99-plano |
| Art. 3: grupos A a E | **Reduzido** para 2 a 3 grupos (B, C, A), por causa da verba de ~R$ 5/dia | Art. 6 desta entrega |
| Art. 7, 8, 11 e 12: conversão, anúncios, marca e PMax fora | **Mantidos**, com os ajustes do 99-plano (título "Hambúrguer no Pão Brioche"; preço só com P7/R10) | — |

**Problemas:**
1. **Configuração desconhecida.** Tipo de campanha, local, termos e conversões estão a verificar. Os padrões do Google jogam contra este caso: "Presença ou interesse" é a opção padrão e recomendada pelo Google (Ajuda 1722038). Campanha inteligente pode aparecer para "pessoas de fora da região que incluíram termos de negócio e de local na busca" (Ajuda 7652860). Com "itaim" no meio, isso aponta para o Itaim Bibi (`PÚBLICO`, ENT-04).
2. **Nenhum pedido medido.** Se houver lance automático, ele otimiza o que estiver como conversão principal, que provavelmente é clique, ligação ou rota (`HIPÓTESE`).
3. **Verba pequena.** ~R$ 4,93/dia (`ESTIMADO`: 150 ÷ 30,4, se o valor declarado for o limite mensal; Ajuda 6385083). Dividida em muitos grupos ou redes, nenhum termo acumula dado.
4. **Perfil não verificado.** A intenção local grátis (Maps) pode estar sem uso.

**Oportunidade:** a intenção "hamburgueria perto de mim / delivery / vila itaim" dentro dos 6 bairros é a mais próxima do pedido que existe. O Perfil capta parte dela sem custo. Os R$ 150 bem configurados viram um **teste barato e medido**, em vez de gasto às cegas.

## 3. Dados utilizados
| Dado | Valor | Origem | Fonte | Período |
|---|---|---|---|---|
| Verba Google | R$ 150/mês; configuração e resultados desconhecidos | DECLARADO | Dono via Eliasaf, resp. 8 | mensal |
| Área | Vila Itaim, Jardim Romano, Vila Nova Itaim, Vila Seabra, Jardim Silva Teles, Vila Aymoré | DECLARADO | Resp. 6 | — |
| Jardim Romano | Divisa Itaim Paulista / Jardim Helena | PÚBLICO | ENT-12 §3 | consulta 2026-12-12 |
| Jardim Silva Teles | Zona Leste; endereços na Av. Marechal Tito com CEP 08160-xxx; uma página marca "Itaquera" (sinal fraco) | PÚBLICO (secundário, inconclusivo) | [listamais](https://www.listamais.com.br/75/bairro/jardim-silva-teles-em-sao-paulo-sp); [VivaReal](https://www.vivareal.com.br/imovel/ponto-comercial-jardim-silva-teles-zona-leste-sao-paulo-247m2-aluguel-RS4200-id-2903553005/) | 2026-12-12 |
| Vila Seabra | Existe em São Paulo: "Rua Itaim – Vila Seabra", CEP 08180-130 (inativo). Distrito não confirmado | PÚBLICO (secundário, inconclusivo) | [ruacep](https://www.ruacep.com.br/sp/sao-paulo/vila-seabra/08180130-rua-itaim/) | 2026-12-12 |
| Vila Aymoré | Grafias "Aimoré/Aimore"; não localizada com segurança | PÚBLICO (inconclusivo) | ENT-12 §3 | 2026-12-12 |
| Modelo da loja | Balcão é o maior canal (atendimento no endereço) | DECLARADO | Resp. 2 | atual |
| CPP_max_próprio (f = 1), 1 lanche | ~5,90 a ≤ 32,90, antes de Emb, E e tp | ESTIMADO | ENT-12 Art. 3 | — |
| Capacidade | até 100 pedidos/h, a confirmar; dias e horários sem dado | DECLARADO | Resp. 5 | — |
| Opções de local | Segmentação: "Presença ou interesse" (padrão e recomendada) ou "Presença". Exclusão: só "Presença". A migração da opção positiva cita Pesquisa, Display e Shopping; a de exclusão cita também Performance Max | PÚBLICO | [Ajuda 1722038](https://support.google.com/google-ads/answer/1722038?hl=pt-BR) | 2026-12-12 |
| Performance Max | Campanha por metas em todo o inventário (YouTube, Display, Pesquisa, Discover, Gmail, Maps). Tem exclusões de marca e palavras-chave negativas | PÚBLICO | [Ajuda 10724817](https://support.google.com/google-ads/answer/10724817?hl=pt-BR) | 2026-12-12 |
| PMax: termos e negativas | Relatório "Termos de pesquisa e páginas de destino para Performance Max" (dados desde mar/2023). Negativas por conta ou campanha para Pesquisa e Shopping. Limite de negativas por campanha elevado a 10.000 (comunicado Google) | PÚBLICO | [Ajuda 16327396](https://support.google.com/google-ads/answer/16327396?hl=en); [Google Business, anúncio PMax](https://business.google.com/br/accelerate/announcements/unlock-more-visibility-and-control-in-performance-max/) | 2026-12-12 |
| Campanha inteligente | Temas de palavras-chave; Pesquisa, Maps, YouTube, parceiros e Display; pode exibir fora da região quando a busca tem termo de negócio + local; Display e parceiros só se desativam pelo suporte. **Negativas e relatório de termos não confirmados na página lida** | PÚBLICO | [Ajuda 7652860](https://support.google.com/google-ads/answer/7652860?hl=pt-BR) | 2026-12-12 |
| IA Max | Camada opcional na Pesquisa: correspondência de termos (ampla e sem palavra-chave), personalização de texto, expansão de URL, "locais de interesse". Correspondência desativável por grupo; texto e URL por campanha | PÚBLICO | [Ajuda 15910187](https://support.google.com/google-ads/answer/15910187?hl=pt-BR); [15909989](https://support.google.com/google-ads/answer/15909989?hl=en) | 2026-12-12 |
| Termos de pesquisa | Campanhas › Insights e relatórios › Termos de pesquisa; download; termos de baixo volume omitidos por privacidade | PÚBLICO | [Ajuda 2472708](https://support.google.com/google-ads/answer/2472708?hl=pt-BR) | 2026-12-12 |
| Conversões principais e secundárias | Principais: coluna "Conversões", usadas nos lances. Secundárias: só observação, em "Todas as conv.", salvo meta personalizada | PÚBLICO | [Ajuda 11461796](https://support.google.com/google-ads/answer/11461796?hl=pt-BR) | 2026-12-12 |
| Orçamento | Até 2× o diário num dia; limite mensal de 30,4× o diário | PÚBLICO | [Ajuda 6385083](https://support.google.com/google-ads/answer/6385083?hl=pt-BR) | 2026-12-12 |
| Aplicação automática de recomendações | Pode adicionar palavras-chave de correspondência ampla, definir Maximizar cliques ou conversões, anúncios dinâmicos etc.; nível de conta; desativável | PÚBLICO | [Ajuda 10279006](https://support.google.com/google-ads/answer/10279006?hl=pt-BR) | 2026-12-12 |
| Perfil (área, links, avaliações), importação off-line, raio, recursos | Como na ENT-04 §3 (9157481, 6218037, 13769188, 7400114, 7012522, 2998031, 1722043, 2404182) | PÚBLICO | ENT-04 | consulta 2026-12-12 |

## 4. Recomendações
| # | Recomendação | Plano de execução | Recursos | Nível de ação | Requer aprovação? |
|---|---|---|---|---|---|
| 1 | **Perfil completo antes de reconfigurar a pesquisa (R9):** híbrida provável, área = bairros localizados entre os 6, `Ref P-1` | Art. 1 (delta da ENT-04 Art. 1); AP-G1 a AP-G4 | Dono (S6) | preparar_alteracao | sim |
| 2 | **Verba: manter os R$ 150/mês sem aumento enquanto VA1 a VA4 rodam** | Recomendação ao dono (D7) | Dono | recomendar | sim (D7) |
| 3 | **VA1 já:** o dono envia os prints e exportações | Art. 2 (checklist) e Art. 3 (lista exata) | Dono / gestor da conta | recomendar | não (pedido de dados) |
| 4 | **Correções de proteção logo depois da VA1, se houver desperdício visível** (não dependem de N nem de R9) | AP-G5 a AP-G12 | Dono / gestor | preparar_alteracao | sim (D7) |
| 5 | **PMax ou campanha inteligente:** proteger primeiro (negativas e local). Se o desperdício continuar ou os controles não existirem, recomendar pausar e substituir por Pesquisa no mesmo valor, depois de R9 | Art. 4; AP-G13 | Dono | recomendar | sim (D7) |
| 6 | **`Ref G-{PEÇA}` em todo clique pago e registro no caixa** (VA2) | Art. 5 | Site (S6), caixa. Tracking **sem especialista ativo** | preparar_alteracao | sim (D1) |
| 7 | **Reconfiguração dentro dos R$ 150, depois de R9:** Pesquisa só na rede de Pesquisa, grupos B, C e A, frase e exata, "Presença", IA Max desligada, CPC manual | Art. 7; AP-G14 | Dono / gestor | preparar_alteracao | sim (D7) |
| 8 | **Regra de decisão manter / corrigir / pausar** com faixa 1/√N, gatilho de zero pedido e teto absoluto | Art. 6 | Orquestrador lê; dono decide | recomendar | sim (D7, D-G4) |
| 9 | **Aumento: só em fórmula, DECISÃO DO DONO** | Art. 9 | Dono | recomendar | sim (D8) |

## 5. Justificativas
| # | Por que | Dados que sustentam | Alternativa descartada e motivo |
|---|---|---|---|
| 1 | Intenção local grátis vem antes da paga; o recurso de local precisa do Perfil vinculado | ENT-12 R9; Ajuda 2404182 | Reconfigurar a pesquisa antes: viola R9 |
| 2 | Pausar sem dado pode cortar pedidos reais; aumentar sem dado viola "gargalo antes de orçamento" | G1, G2 | Pausar já, sem VA1 / aumentar: descartados pelas condições aprovadas |
| 4 | Gasto fora da área ou em homônimo é desperdício crítico que se vê na configuração; não precisa de N | Skill §9; ENT-12 rec. 2 | Esperar N_min para corrigir: paga semanas de desperdício conhecido |
| 4 × 7 | **Conflito R9 × D7 resolvido:** corrigir o que desperdiça é proteção (permitido já). Reestruturar ou otimizar é "otimizar a pesquisa paga" (depois de R9) | ENT-12 R9 e rec. 2 | Tratar tudo como otimização: manteria desperdício até o Perfil ficar pronto |
| 5 | PMax e campanha inteligente distribuem a verba entre redes e otimizam a conversão informada, que hoje não é pedido. A campanha inteligente pode exibir fora da área quando a busca tem local | Ajuda 10724817, 7652860; ENT-04 Art. 12 | Manter PMax ou inteligente como está: sem controle de geografia ou termo comprovado |
| 6 | Sem código não há CPP; clique, ligação e rota nunca são pedido (R1) | 99-plano | Usar a conversão da plataforma: mede intenção |
| 7 | Com ~R$ 5/dia, cada grupo extra divide o pouco dado que existe | Art. 6 | Grupos A a E da ENT-04: dilui o N |
| 8 | Com N pequeno, CPP_obs oscila ±1/√N; decidir com N = 3 é ruído | 99-plano | Decidir por CPP pontual: falso positivo ou negativo |

## 6. Hipóteses
| Hipótese | Como testar | Métrica | Duração | Critério de sucesso |
|---|---|---|---|---|
| HG1 (= H4). Perfil completo gera pedidos `P` | `Ref P-1` no link do Perfil + origem declarada | Pedidos confirmados `P` | 4 semanas · HIPÓTESE | > 0 e crescendo |
| HG6 (= H6). A campanha atual (`G-X1`) gera pedido com CPP ≤ CPP_max_próprio | VA2 + VA3 sobre a configuração herdada, depois das correções de proteção | Investimento ÷ pedidos `Ref G` | ≥ 2 semanas e até 8 semanas · HIPÓTESE | Abaixo da faixa (Art. 6) |
| HG2'. A Pesquisa reconfigurada (`G-B1`, `G-C1`, `G-A1`) tem CPP menor que `G-X1` | Comparação sequencial (antes e depois), mesmos dias da semana | CPP por período | 4 + 4 semanas · HIPÓTESE | CPP menor fora das duas faixas |
| HG4. Termos de bairro convertem melhor que "perto de mim" | Grupos B × C | Pedidos `G-B1` × `G-C1` | Dentro do HG2' | Diferença fora da faixa (raramente acontece com este N) |
| HG7. Termos de bairro não têm homônimo relevante | WebSearch do orquestrador + 1º relatório de termos | Termos de fora da área com gasto | 2 semanas | Zero gasto em homônimo |

## 7. Riscos
| Risco | Probabilidade | Impacto | Mitigação |
|---|---|---|---|
| Negativar a própria região ("itaim", "vila nova", um bairro da área) | média | alto | Lista I-bis ampliada (Art. 8); conferir antes de salvar |
| Área do Perfil maior que a real (ex.: "Itaim Paulista" inteiro no lugar de bairro não encontrado) | média | alto | Só bairros encontrados; o resto vai na descrição (AP-G2) |
| Os bairros de localização inconclusiva serem mal segmentados | alta | médio | Geografia marcada como dependente; relatório de locais na 1ª semana |
| N pequeno não permitir decidir em 8 semanas | alta | médio | Gatilho de zero pedido e teto absoluto (Art. 6); o dono decide no fim do prazo |
| Comparação antes e depois confundida por sazonalidade ou pelo Perfil novo | alta | médio | Mesmos dias da semana; registrar a data de cada mudança; resultado tratado como HIPÓTESE |
| Aplicação automática reverter as correções (ampla, lances) | média | médio | AP-G12 (desligar) |
| Site não conseguir inserir o `Ref` | média | alto | Fallback: origem declarada (VA2 fica DECLARADO, não RASTREADO; dito no relatório) |
| Mídia em janela sem folga (uma atendente no pico) | média | alto | AP-G10 condicionado a S3 e C_ociosa > 0 |
| Prints com dados de pagamento ou e-mails | média | médio | Instrução de borrar (Art. 3); arquivos em `data/imports/` |

## 8. Indicadores
| Indicador | Tipo | Linha de base e origem | Meta | Prazo |
|---|---|---|---|---|
| CPP_G = investimento Google (RASTREADO, exportação) ÷ pedidos `Ref G` (CONFIRMADO no caixa + código) | negócio | sem dado | ≤ CPP_max_próprio, fora da faixa 1/√N | semanas 2 a 8 |
| Margem gerada = Σ M_próprio dos pedidos G − investimento | negócio | sem dado (S2) | > 0 | semana 8 |
| Pedidos `P` (Perfil) | negócio | 0 medidos | > 0 e crescendo | 4 semanas depois do Perfil |
| % do custo fora dos 6 bairros (relatório de locais) | apoio (desperdício) | a verificar na S5 | ~0 | D+7 depois das correções |
| % do custo em termos sem intenção ou Itaim Bibi | apoio (desperdício) | a verificar na S5 | tendendo a 0 | semanal |
| Parcela de impressões perdida (orçamento), na Pesquisa | apoio (condição de D8) | a verificar | só lida para D8 | semana 8 |
| Origem declarada "Google" (anúncio ou Maps), separada | apoio (R17) | sem dado | conferência | semanal |
| Avaliações reais no Perfil | apoio | não verificado | crescer, sem incentivo | contínuo |

## 9. Próxima ação
- **O quê:** (1) o orquestrador envia ao dono a lista do Art. 3, junto com S5 e S6, mais P-G1. (2) O dono executa o Art. 1 (Perfil). (3) Começa o registro de `Ref G-X1` e `Ref P-1` no caixa (AP-G15). (4) O orquestrador fecha a localização de Vila Seabra, Jardim Silva Teles e Vila Aymoré e checa homônimos dos 6 bairros (Art. 8). · **Quem:** orquestrador e dono · **Depende de:** G3 (Eliasaf) · **Quando:** ao aprovar o G3. Releitura com a VA1 assim que os prints chegarem.

## Lacunas
| Dado que falta | Impacto | Quem fornece |
|---|---|---|
| S5: tipo de campanha, configurações, termos, locais, conversões (Art. 3) | Bloqueia a VA1 e todos os "antes" | Dono / gestor |
| S6: quem administra conta e Perfil | Quem aplica as mudanças e quem exporta | Dono |
| P-G1: retirada? consumo no local? | Atributos e tipo de empresa no Perfil | Dono |
| S3: dias, horários, entregadores, atendentes | Programação (AP-G10) e horário do Perfil | Dono |
| Localização de Vila Seabra, Jd. Silva Teles e Vila Aymoré | Área do Perfil, local da campanha, termos de bairro | Orquestrador (leitura pública) / dono (CEPs atendidos) |
| S2 e D2 | CPP_max_próprio fechado | Dono (financeiro **sem especialista ativo**, Fase 3) |
| D1 | O que conta como pedido confirmado | Dono |
| D-G4: k e prazo máximo | Regra de parada | Dono |
| Se o site consegue ler `utm_content` e pôr o `Ref` no WhatsApp | VA2 RASTREADO ou só DECLARADO | Quem administra o site (S6) |
| Negativas e termos em campanha inteligente | Se dá para proteger sem migrar | Prints (Art. 3, item 4); documentação não confirmou |

## Dependências e conflitos
- **Tracking sem especialista ativo (Fase 2):** `Ref`, leitura de UTM pelo site, importação off-line futura. O Art. 5 é especificação, não implementação (R23).
- **Copy sem especialista ativo (Fase 2):** descrição do Perfil e anúncios continuam como referência da ENT-04 Art. 8, com os ajustes do 99-plano.
- **Financeiro sem especialista ativo (Fase 3):** M, f e CPP_max só em fórmula e faixa.
- **E3 (Meta):** mesma área, mesmo horário, mesma regra de `Ref`. Um pedido tem uma única origem paga, a do código (99-plano).
- **E5 (follow-up):** "como nos conheceu" separa "Google: anúncio" de "Google: Maps/busca". O pedido de avaliação vai a todos, sem incentivo e sem filtro (7400114). **Sugestão à E5:** incluir o convite a avaliar no material do balcão (`Q-2`), visível a todos os clientes, para não restringir o pedido aos clientes do delivery.
- **Conflito R9 × correção imediata:** resolvido na seção 5. Proteção já; reestruturação depois do Perfil.
- **Conflito "comparar G-X1 × reconfigurada" × verba pequena:** não dá para rodar as duas ao mesmo tempo sem dividir R$ 150. A comparação sequencial fica rotulada `HIPÓTESE` (Risco).
- **iFood:** o bloco V de negativas e os links de terceiros no Perfil continuam como decisão do dono (D-G3). R11 proíbe mídia para a loja do iFood.

## Aprovações necessárias
- [ ] **D7 (DECISÃO DO DONO):** manter os R$ 150 sem aumento enquanto VA1 a VA4 rodam; aplicar AP-G5 a AP-G13 conforme a VA1; e, depois de R9, AP-G14.
- [ ] Edição do Perfil AP-G1 a AP-G4 (o dono executa), com P-G1 e D-G2/D-G3.
- [ ] D1 (pedido confirmado) e AP-G15 (registro `Ref` no caixa).
- [ ] D-G4: k e prazo máximo da leitura (Art. 6).
- [ ] Mudança no site para levar `utm_content` ao texto do WhatsApp (Fase 2, S6).
- [ ] Código `G-X1` para a configuração herdada (proposta a validar pelo orquestrador).
- [ ] **D8 (DECISÃO DO DONO):** qualquer aumento, só pela fórmula do Art. 9.

Nenhum registro `APR-` foi criado.

---

## Artefatos

### Artefato 1. Business Profile: delta sobre a ENT-04 Art. 1 (os 20 itens continuam; só mudam os abaixo)
| # | Item | Situação | Ação | Responsável | Depende de |
|---|---|---|---|---|---|
| 1–3 | Existência, verificação, duplicatas | Não verificados | Igual à ENT-04. **Novo:** conferir se o pino do site (link do Maps) aponta para o perfil que o dono controla | Dono | S6 |
| 5 | Tipo de empresa | **Híbrida provável:** há atendimento no balcão (resp. 2) | Endereço visível + área de serviço. **Confirmar P-G1** (retirada? mesas?) antes de marcar atributos | Dono | P-G1 |
| 7 | Área de serviço | 6 bairros `DECLARADO` | Incluir **só** os bairros que a interface encontrar pelo nome exato (até 20 áreas, sem raio; Ajuda 9157481). Jardim Romano: localizado. **Vila Seabra, Jd. Silva Teles, Vila Aymoré/Aimoré: dependem da checagem.** Se não aparecerem, **não** substituir por "Itaim Paulista" ou "Itaquera" (área maior que a real); citar os nomes na descrição | Dono | Orquestrador (localização) |
| 9 | Horário | Sem dado | Horário de S3; igual em site, WhatsApp e Instagram | Dono | S3 |
| 11 | Site | — | `https://entreirmaosburguer.com.br/?utm_source=gbp&utm_medium=organic&utm_campaign=ei-perfil-{aaaamm}&utm_content=P-1` (99-plano) | Dono | — |
| 12/14 | Cardápio e links de pedido | — | Mesma UTM com `utm_content=P-1`; o carrinho põe `Ref: P-1[-nnnn]` no texto do WhatsApp (Art. 5) | Site (S6) | Art. 5 |
| 15 | Atributos | — | "Consumo no local" / "Retirada" / "Entrega" **só se verdadeiros** (P-G1) | Dono | P-G1 |
| 16 | Descrição | — | ENT-04 Art. 1, com {bairros} = os 6 nomes e {horário} = S3. Sempre "Vila Itaim, Zona Leste" | Orquestrador (copy parcial) → dono | D-G2 |
| 17 | Fotos | — | **Novo:** fachada e balcão (há atendimento no endereço), além dos produtos reais | Dono | — |
| 18 | Avaliações | Não verificadas | Pedir a **todos** os clientes reais, sem incentivo e sem filtro (7400114); balcão via material visível a todos (sugestão à E5); responder a todas | Equipe; E5 | E5 |
| 21 (novo) | Vínculo com o Google Ads | A verificar | Vincular o Perfil verificado à conta (recurso de local, Ajuda 2404182). Se a campanha atual for inteligente, conferir a qual Perfil ela está ligada | Dono / gestor | S5, S6 |

### Artefato 2. Checklist VA1 da conta (ler nos prints do Art. 3)
| # | Verificar | Sinal de desperdício | Recomendação ao dono (D7) |
|---|---|---|---|
| 1 | **Tipo de cada campanha ativa** (Pesquisa, Performance Max, Inteligente, Display, Demand Gen, Vídeo) | Qualquer tipo diferente de Pesquisa | Art. 4 |
| 2 | Orçamento diário × R$ 150 declarado | Diário × 30,4 ≠ ~150 | Só reportar a divergência ao dono; não mudar valor |
| 3 | Redes | Parceiros de pesquisa ou Display ligados | AP-G9 |
| 4 | Locais segmentados e excluídos; **opção de local** | Cidade inteira, raio genérico, "Presença ou interesse", "itaim" como local | AP-G5, AP-G6 |
| 5 | **Relatório de locais** (onde o usuário estava) | Custo fora dos 6 bairros | AP-G6 |
| 6 | **Termos de pesquisa** 30/90 dias | itaim bibi, faria lima, vila olímpia; receita, vaga, ifood; marcas de redes | AP-G7 |
| 7 | Palavras-chave e correspondência; **IA Max** | Ampla, IA Max ou "itaim" sozinho | AP-G8 |
| 8 | Negativas (campanha, grupo, listas) | Ausentes **ou** algum termo protegido negativado (Art. 8) | AP-G7 |
| 9 | **Conversões:** ações, principal ou secundária, origem | Clique, ligação, rota ou "ações locais" como **principal** com lance automático | AP-G11 |
| 10 | Estratégia de lances | Maximizar conversões, CPA ou ROAS desejado sem pedido importado | AP-G14 (na reconfiguração); antes disso, reportar |
| 11 | **Programação** | Anúncio com a loja fechada ou 24 h | AP-G10 |
| 12 | Anúncios e recursos | Preço sem P7, desconto, urgência, "Itaim" sem "Vila", URL final no iFood, wa.me sem `Ref` | AP-G13 |
| 13 | Aplicação automática de recomendações | Ligada | AP-G12 |
| 14 | Codificação automática e fuso (São Paulo) | Desligada, ou fuso errado | Reportar (requisito da importação futura, Ajuda 7012522) |

### Artefato 3. Lista exata de prints e exportações a pedir ao dono
Período: **últimos 30 dias** (e 90 dias se houver). Arquivos vão para `data/imports/`, fora do Git. **Borrar** dados de cartão, e-mails e nomes de pessoas. **Não enviar senhas nem convidar acesso nesta fase.**

1. **Campanhas:** tabela com Campanha, Tipo, Status, Orçamento, Estratégia de lances, Custo, Impressões, Cliques, Conversões e Todas as conversões. Print + download CSV.
2. **Configurações de cada campanha:** redes, locais com "Opções de local" expandidas, idioma, programação, IA Max e data de início. Print.
3. **Relatório de locais** (onde os usuários estavam), por campanha. Download.
4. **Termos de pesquisa** (Campanhas › Insights e relatórios › Termos de pesquisa). Em PMax: "Termos de pesquisa e páginas de destino para Performance Max". Em campanha inteligente: a tela de temas de palavras-chave e, se houver, a de pesquisas que acionaram os anúncios. Download.
5. **Palavras-chave** com tipo de correspondência. Download.
6. **Palavras-chave negativas:** de campanha, de grupo e listas compartilhadas. Download.
7. **Metas › Conversões › Resumo:** nome, origem, principal ou secundária, contagem, janela. Print.
8. **Anúncios e recursos:** títulos, descrições, URLs finais, sitelinks, chamada, local, mensagem. Download.
9. **Programação de anúncios** (dias e horas). Print.
10. **Recomendações › Aplicação automática** (o que está ligado). Print.
11. **Configurações da conta:** fuso horário, codificação automática. Print.
12. **Faturamento › Transações** dos últimos 3 meses (só datas e valores; borrar o meio de pagamento). Print.
13. **Acesso e segurança:** só os **papéis** (administrador, padrão, leitura), com e-mails borrados (S6). Print.
14. **Business Profile:** tela do perfil (status de verificação, categoria, área, horário) e "Desempenho" de 30 dias (apoio). Print.

### Artefato 4. Se a campanha atual for Performance Max ou campanha inteligente
| Situação na VA1 | Avaliação | Recomendação ao dono (D7) |
|---|---|---|
| **PMax**, gasto concentrado em Display, YouTube ou Discover, ou locais fora da área | PMax otimiza a conversão informada em todo o inventário (Ajuda 10724817); sem pedido importado, otimiza apoio. A opção positiva "Presença" não foi confirmada para PMax (1722038 só cita Pesquisa, Display e Shopping na migração positiva) | **Pausar** a PMax e, **depois de R9**, criar a Pesquisa do Art. 7 com o mesmo valor (AP-G13) |
| **PMax**, gasto quase todo em Pesquisa e dentro da área | Dá para proteger: negativas por campanha (até 10.000; Ajuda 16327396 e comunicado) e exclusões | Proteger já (AP-G7). Migrar para Pesquisa depois de R9 (ENT-04 Art. 12 continua: PMax só com CPP provado) |
| **Inteligente**, termos ou locais fora da área, ou sem tela de termos ou negativas | Pode exibir fora da região quando a busca tem termo de local (Ajuda 7652860), e "itaim" leva ao Itaim Bibi. Display e parceiros só saem pelo suporte | Remover temas com "itaim" sozinho. Se não houver controle de termos, **pausar** e substituir pela Pesquisa do Art. 7 depois de R9 |
| **Inteligente**, tudo dentro da área e com termos de intenção | Risco baixo e controle limitado | Manter até a VA3 com `Ref G-X1`; migrar na reconfiguração |
| **Pesquisa** | Corrigível | AP-G5 a AP-G12 |

### Artefato 5. `Ref G-{PEÇA}` e como o pedido confirmado vira conversão (tracking **sem especialista ativo**)
- **Códigos:**
  - `G-X1` = campanha atual como está (proposta nova, a validar pelo orquestrador).
  - `G-B1`, `G-C1`, `G-A1` = grupos da reconfiguração (99-plano).
  - `P-1` = links do Perfil.
  - Com carrinho: `-{nnnn}`.
- **Caminho agora (Fase 1):**
  1. A URL final carrega `utm_source=google&utm_medium=cpc&utm_campaign=ei-pesquisa-local-{aaaamm}&utm_content=G-{PEÇA}`.
  2. O site lê `utm_content` e põe `Ref: G-{PEÇA}[-nnnn]` no texto pré-preenchido do WhatsApp.
  3. O caixa registra o `Ref` ao confirmar (D1), com valor e bairro.
  4. Toda semana: investimento da exportação (RASTREADO) ÷ pedidos `Ref G` = CPP_G.
- **Ligação, rota e clique** não carregam `Ref`. Viram origem declarada e são reportados à parte (R17). Nunca contam como pedido.
- **Na conta:** toda conversão existente fica **secundária** (Ajuda 11461796), porque nenhuma é pedido.
- **Fase 2:** "Pedido confirmado (importado)" via GCLID (ENT-04 Art. 7, rota Data Manager / Central de dados; Ajuda 2998031). Com R$ 150/mês o volume não sustenta lance automático. A importação serve para relatório e para preparar uma verba futura (D8).
- **Fallback, se o site não inserir o `Ref`:** só origem declarada. A VA2 fica `DECLARADO`, e o relatório diz isso.

### Artefato 6. Regra de decisão manter / corrigir / pausar (recomendação ao dono, D7)
**Contas de referência (`ESTIMADO`):**
- **Pedidos G para empatar (f = 1):** 150 ÷ M. Com M = 32,90 → ≈ 4,56/mês. Com M = 5,90 → ≈ 25,42/mês.
- **Incerteza:** com N = 4,56, 1/√N ≈ 0,47 (±47%). Com N = 10, ±32%.
- **Tempo até N_min = 10:** 10 × CPP_obs ÷ 150 meses. Se CPP_obs = 32,90 → ≈ 2,2 meses.

| Ordem | Condição | Leitura | Recomendação |
|---|---|---|---|
| 0 | Desperdício visível na VA1 (Art. 2) | Configuração, não precisa de N | **Corrigir já** (AP-G5 a AP-G13). Se não for corrigível → **pausar essa parte** |
| 1 | CPP_obs > valor médio dos pedidos G (CONFIRMADO) | Prejuízo certo, qualquer CMV | **Pausar** |
| 2 | Investimento acumulado ≥ k × CPP_max_próprio com **0** pedidos `Ref G` | Se o CPP real fosse igual ao teto, a chance de 0 pedidos seria e^−k: ≈ 13,5% com k = 2; ≈ 5,0% com k = 3 (`ESTIMADO`) | **Corrigir.** Se repetir depois da correção → **pausar**. k = D-G4 (2 a 3 é `HIPÓTESE` da rodada 0). Com o teto de 32,90: 65,80 a 98,70, ou seja, ≈ 0,44 a 0,66 mês (`ESTIMADO`) |
| 3 | N ≥ 1 e CPP_obs > 32,90 × (1 + 1/√N) | Acima até do maior teto f = 1 da faixa, seja qual for S2 ou D2 | **Corrigir** (reconfiguração). Se persistir num 2º ciclo → **pausar** |
| 4 | N ≥ N_min e CPP_obs < CPP_max_próprio × (1 − 1/√N) | Abaixo do teto | **Manter, sem aumento.** Elegível para avaliar D8 |
| 5 | Qualquer outro caso | **Inconclusivo** | Manter sem aumento até o prazo máximo (8 semanas · `HIPÓTESE`, D-G4). No fim, levar ao dono: manter ou pausar |
| Freio | Pedidos totais ou margem total da loja abaixo da base nos mesmos dias (R4), ou janela sem C_ociosa (R6) | — | Revisar ou tirar a janela, mesmo com CPP bom |

Antes de S2 e D2, a condição 4 não fecha (CPP_max_próprio é só faixa). Até lá, só as condições 0 a 3 e o "inconclusivo" valem.

### Artefato 7. Reconfiguração dentro dos R$ 150 (depois de R9; preparada, condicionada)
- **Campanha:** Pesquisa – Local – Pedir agora. Só rede de Pesquisa. **IA Max desligada.** Orçamento: **o mesmo da campanha atual** (a verificar na S5).
- **Grupos**, no máximo 3, para concentrar dado. Termos e correspondência da ENT-04 Art. 3:
  - `G-B1` Perto de mim: [hamburgueria perto de mim], [hambúrguer perto de mim], "hamburgueria aberta".
  - `G-C1` Bairro: [hamburgueria vila itaim], [hamburgueria itaim paulista], [hamburgueria zona leste] e "hambúrguer vila itaim". **Vila Nova Itaim, Jardim Romano e os outros 4 bairros entram só depois da checagem de homônimos (Art. 8).**
  - `G-A1` Delivery: [hamburgueria delivery], [hambúrguer delivery]. Só se a geografia estiver correta, porque "delivery" sem bairro depende inteiramente de "Presença".
- **Geografia:** AP-G6. **Programação:** AP-G10. **Lance:** CPC manual. Teto CPC_max ≤ CPP_max_próprio × TC (ENT-04 Art. 7). Antes de haver TC, o menor lance que dá impressão nos grupos B e C.
- **Anúncios:** ENT-04 Art. 8, com os ajustes do 99-plano: título 6 → "Hambúrguer no Pão Brioche"; título 9 e qualquer preço só com P7/R10; título 11 → "Entregamos em {bairros}"; sem desconto ou urgência. Copy **sem especialista ativo**.

### Artefato 8. Negativas e termos protegidos (delta sobre a ENT-04 Art. 4)
- **Bloco I** (frase): mantido (itaim bibi; itaimbibi; bibi; faria lima; juscelino kubitschek; vila olímpia / vila olimpia; joão / joao cachoeira). Entorno extra **só em frase e com o nome completo** (ex.: "vila nova conceição").
- **I-bis (nunca negativar), ampliado:** itaim; vila itaim; itaim paulista; **vila nova itaim**; **vila nova** (sozinho); **cachoeira** (sozinho); jardim romano / jd romano; vila seabra; jardim silva teles / silva teles; vila aymoré / aimoré / aimore. **Antes de salvar qualquer lista, procurar esses termos dentro dela.**
- **Bloco II:** zona sul, zona oeste, zona norte, centro já. Bairros vizinhos fora da área só depois de localizar os 3 bairros pendentes.
- **Blocos III, IV, VI, VII, VIII, X:** iguais. **V (iFood) e IX:** iguais, decisão do dono.
- **Checagem de homônimos (orquestrador), por bairro:**
  1. Busca pública "{bairro}" + hamburgueria, e "{bairro}" sozinho.
  2. Anotar ocorrências em outras cidades ou bairros. **HIPÓTESE a verificar:** "Silva Teles" também nomeia logradouro em outra região de São Paulo; "Jardim Romano" e "Vila Seabra" podem existir em outros municípios.
  3. O termo só entra no grupo C sem homônimo relevante, ou com o homônimo coberto por negativa e "Presença".
  4. Revisar o 1º relatório de termos.

### Artefato 9. Aumento de verba: fórmula, **DECISÃO DO DONO** (D8, R25)
Verba_G_mês ≤ min( V_autorizada pelo dono ; CPP_max_próprio × N_G_cap ), com:
- N_G_cap = parcela de Σ_j C_ociosa_j do mês atribuída ao Google (R6);
- só avaliar se a VA1 a VA4 estiverem concluídas, a condição 4 do Art. 6 for atendida, V1 a V6 estiverem cumpridos **e** houver **parcela de impressões perdida por orçamento > 0** na Pesquisa. Sem demanda perdida por orçamento, mais verba não compra mais intenção.

Nenhum valor em reais é proposto.

### Artefato 10. Alterações preparadas (onde · antes → depois · motivo · risco · como desfazer · indicador · verificação)
"S5" = a verificar na exportação. D = data em que o dono aplicar.

| Id | Onde | Antes → depois | Motivo (ENT) | Risco | Como desfazer | Indicador | Verificação |
|---|---|---|---|---|---|---|---|
| AP-G1 | Perfil › tipo e endereço | desconhecido → híbrida (endereço visível + área) | ENT-12 rec. 5; resp. 2; P-G1 | Tipo errado se não houver atendimento ao público | Editar o tipo | Perfil publicado; pedidos `P` | D+2 (edições em até 48 h) |
| AP-G2 | Perfil › área de serviço | não publicada → bairros localizados entre os 6 | ENT-12 Art. 5 | Área incompleta (3 pendentes) | Remover ou editar áreas | Pedidos `P` com bairro dentro da área | D+2; revisar depois da localização |
| AP-G3 | Perfil › site e links | S5 → URLs com `utm_content=P-1` | 99-plano | Link de pedido rejeitado (ENT-04, item 14) | Voltar ao link anterior | Pedidos `Ref P-1` | D+7 |
| AP-G4 | Perfil › horário e descrição | não publicados → S3 + texto do Art. 1 | ENT-12 rec. 4 | Horário errado gera pedido recusado | Editar | % de conversas só sobre horário | D+14 |
| AP-G5 | Campanha › Opções de local | S5 → "Presença" | ENT-04 Art. 5; Ajuda 1722038 | Menos impressões | Voltar a "Presença ou interesse" | % de custo fora da área | D+7 |
| AP-G6 | Campanha › Locais | S5 → bairros (se a interface aceitar) ou raio inscrito com exclusões. **Depende da localização dos 3 bairros** | ENT-12 R7 | Cobertura menor que a área | Restaurar a lista anterior (print) | Relatório de locais | D+7 |
| AP-G7 | Conta › lista de negativas compartilhada | S5 → blocos I, II (parcial), III, IV, VI, VII, X; V e IX conforme o dono; conferência do I-bis | ENT-04 Art. 4; Art. 8 | Bloquear a região (I-bis) | Remover o termo da lista | % de custo em termos sem intenção | D+7 e semanal |
| AP-G8 | Campanha / grupos | S5 → frase e exata, sem "itaim" sozinho, IA Max desligada | ENT-04 Art. 3 e 5; Ajuda 15910187 | Menos volume | Reativar | Termos de pesquisa | D+7 |
| AP-G9 | Campanha › Redes | S5 → só Pesquisa | Skill §9 | Menos alcance | Religar | Custo por rede | D+7 |
| AP-G10 | Campanha › Programação | S5 → horário de S3 menos janelas com C_ociosa = 0. **Condicionado a S3** | R5, R6 | Perder pedidos fora das janelas | Restaurar a programação | Pedidos recusados ou atrasados; CPP por janela | D+14 |
| AP-G11 | Metas › Conversões | S5 → clique, ligação, rota e ações locais como **secundárias** | R1, R16; Ajuda 11461796 | Lance automático sem sinal (por isso AP-G14) | Voltar a principal | Colunas Conversões × Todas as conv. | D+7 |
| AP-G12 | Recomendações › Aplicação automática | S5 → desligada | Ajuda 10279006 | Nenhum relevante | Religar | Histórico de mudanças | D+7 |
| AP-G13 | Anúncios / destino; ou campanha PMax ou inteligente | S5 → sem preço não confirmado, sem iFood, sem "Itaim" sem "Vila", URL com `Ref`; **ou** pausar PMax/inteligente (Art. 4) | R10, R11, Art. 4 | Pausa corta pedidos reais, se existirem | Reativar a campanha ou o anúncio | Pedidos `Ref G` antes e depois | D+14 |
| AP-G14 | Nova campanha de Pesquisa (Art. 7), **depois de R9** | S5 → Pesquisa B/C/A, CPC manual, **mesmo orçamento** | ENT-04 Art. 10; esta ENT | Período de aprendizado sem pedidos | Pausar a nova e reativar a antiga | CPP_G (Art. 6) | Semanas 4 e 8 |
| AP-G15 | Caixa / registro | sem código → coluna `Ref` + valor + bairro | ENT-12 rec. 1; 99-plano | Equipe não registrar | — | % de pedidos com `Ref` ou origem | D+7 |

---
**Documentação oficial e fontes consultadas em 2026-12-12:**
- Opções de local: https://support.google.com/google-ads/answer/1722038?hl=pt-BR
- Performance Max: https://support.google.com/google-ads/answer/10724817?hl=pt-BR
- Termos de pesquisa na PMax: https://support.google.com/google-ads/answer/16327396?hl=en
- Comunicado de negativas e termos na PMax: https://business.google.com/br/accelerate/announcements/unlock-more-visibility-and-control-in-performance-max/
- Campanhas inteligentes: https://support.google.com/google-ads/answer/7652860?hl=pt-BR
- IA Max: https://support.google.com/google-ads/answer/15910187?hl=pt-BR e https://support.google.com/google-ads/answer/15909989?hl=en
- Relatório de termos de pesquisa: https://support.google.com/google-ads/answer/2472708?hl=pt-BR
- Conversões principais e secundárias: https://support.google.com/google-ads/answer/11461796?hl=pt-BR
- Orçamento médio diário: https://support.google.com/google-ads/answer/6385083?hl=pt-BR
- Aplicação automática de recomendações: https://support.google.com/google-ads/answer/10279006?hl=pt-BR
- Palavras-chave negativas: https://support.google.com/google-ads/answer/2453972?hl=pt-BR
- Localização dos bairros (secundárias, inconclusivas):
  - https://www.listamais.com.br/75/bairro/jardim-silva-teles-em-sao-paulo-sp
  - https://www.vivareal.com.br/imovel/ponto-comercial-jardim-silva-teles-zona-leste-sao-paulo-247m2-aluguel-RS4200-id-2903553005/
  - https://www.ruacep.com.br/sp/sao-paulo/vila-seabra/08180130-rua-itaim/
- Demais páginas (Perfil 9157481, 6218037, 13769188; política 7400114; 7012522, 2998031, 1722043, 2404182, 6118): como na ENT-04, consultadas em 2026-12-12.

**Pontos de atenção do especialista para o orquestrador:**
1. Não confirmei na documentação se a campanha inteligente tem negativas ou relatório de termos. Fica para os prints (Art. 3, item 4).
2. A página 1722038 se contradiz sobre onde as opções de local valem. Não afirmo que a PMax aceita "Presença" na segmentação positiva.
3. O código `G-X1` é proposta nova dentro do padrão único e precisa de validação.

---

## Validação do orquestrador
Ver `02-validacao-G3.md` (validação conjunta da ENT-13 e da ENT-14: contas, cruzamento Meta × Google, padrão de código e pontos para o G3).
