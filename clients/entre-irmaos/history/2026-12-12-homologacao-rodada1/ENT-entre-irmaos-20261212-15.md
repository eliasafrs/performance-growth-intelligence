---
tipo: ENTREGA
id: ENT-entre-irmaos-20261212-15
responde_a: PED-entre-irmaos-20261212-15
rodada: 1
cliente: entre-irmaos
especialista: followup-specialist (Skill intelligent-followup)
status: parcial
confianca: media   # média no desenho e na conformidade (canal, LGPD, avaliações); baixa no impacto: nenhuma conversa observada, todos os intervalos são HIPÓTESE
nivel_de_acao: preparar_alteracao   # só como documento; nenhuma mensagem é enviada ou agendada
requer_aprovacao: sim
depende_de: [ENT-entre-irmaos-20261212-12, ENT-entre-irmaos-20261212-13, ENT-entre-irmaos-20261212-14, ENT-entre-irmaos-20261212-11, ENT-entre-irmaos-20261212-05]
---

<!-- Registrada pelo growth-orchestrator a partir da resposta do followup-specialist (o especialista não escreve arquivos). Texto integral do especialista abaixo; a seção "Validação do orquestrador" no fim é do orquestrador. -->

## Resumo executivo
A rodada 0 (ENT-05) desenhou um atendimento que converte quem já está na conversa. A rodada 1 trata o gargalo de **demanda de delivery** (ENT-11) e muda o centro do follow-up. O fluxo novo mais importante não tem mensagem iniciada pela loja: é **o balcão gerando conversas no WhatsApp**. O cliente recebe um cartão com QR (`Q-2`). O QR abre o WhatsApp com o texto pré-preenchido `Ref: Q-2`, e quem decide escrever é o cliente. O consentimento é pedido dentro dessa conversa, separado da compra, e o registro é o próprio "SIM" da pessoa, com data e hora. O caixa não anota telefone nenhum.

O resto do desenho:
- primeira resposta já com os 6 bairros;
- uma retomada no mesmo turno por conversa (duas só no pagamento), suspensa por um **semáforo de atendimento** sempre que a atendente estiver no balcão ou com fila (R6);
- registro do `Ref` copiado letra por letra no momento da confirmação;
- pós-entrega igual para todos os pedidos do canal próprio;
- base antiga parada até a S7.

Medido em minutos de atendimento, o custo é pequeno e a entrega o expressa por fórmula (Art. 9). Ganho esperado: mais conversas vindas do balcão (`Q-2`), conversão maior e uma base própria com consentimento demonstrável. Hoje tudo isso é `HIPÓTESE`, com teste definido.

## 1. Contexto
- **Pergunta (PED-15):** que fluxos levam o cliente do balcão ao delivery com consentimento (H7), aumentam a conversão de conversa em pedido confirmado no mesmo turno e preparam a recompra só com consentimento demonstrável, sem sobrecarregar a única atendente?
- **Objetivo de negócio:** pedidos de delivery confirmados = 5 × B (`DECLARADO`, resp. 12). Só contam pedidos com M > 0 (R24). Freio: total da loja, balcão + delivery (R4).
- **Restrições aplicadas:** R1, R5, R6, R10, R12, R14, R18–R20 e R22–R24 (ENT-12 Art. 8). Condições do G1 ao G3. Tracking e copy **sem especialista ativo** (R23). Chatbot só como desejo de fase futura (R20): esta entrega usa apenas recursos do app WhatsApp Business.
- **Ciclo de compra:** impulso. A decisão leva minutos (`niches/hamburgueria/followup.md`). Por isso as retomadas contam em minutos dentro do turno e a recompra em semanas.
- **O que chega da mídia (G3):**
  - Meta: `Ref: M-{PEÇA}` (ex.: `M-X1`, `M-V1`, `M-L1`).
  - Google: `Ref: G-{PEÇA}`, só quando o site leva o código.
  - Perfil: `P-1`.
  - Balcão: `Q-2`. Embalagem: `Q-1`.
  - Cada pedido tem uma única origem paga.

### O que muda em relação à ENT-05 (rodada 0) e o que continua
| Elemento da ENT-05 | Rodada 1 | Motivo |
|---|---|---|
| Art. 1, regras do canal | **Continua.** Fontes de 2026-12-12; nesta entrega foram verificados de novo os recursos do app e o link com mensagem pré-preenchida | ENT-05 Art. 1 |
| D-F1, app Business ou Platform | **Muda:** só app WhatsApp Business. A Platform sai da recomendação desta fase, assim como qualquer ferramenta de automação | R20; G2 |
| S0, primeira resposta | **Muda:** os 6 bairros já entram no texto (`DECLARADO`). Taxa e horário viram campos a preencher, e há uma versão que funciona hoje sem eles | Resp. 6; S2, S3 |
| Situação nova SB, balcão → WhatsApp (`Q-2`) | **Nova** (Art. 3) | H7; ENT-12 rec. 3 |
| S1–S4, retomadas | **Continuam** (intervalos e limites), com dois acréscimos: **semáforo** que suspende as retomadas (R6) e etiqueta "Aguardando cliente" para lembrar sem automação | R6; R20 |
| "Como nos conheceu" | **Muda:** lista v2 com "balcão" separado de "cartão/QR", Google anúncio × Maps mantido, e regra de copiar o código exatamente | H7; G3; ENT-14 |
| S6, loja fechada | **Continua** | ENT-05 |
| S7, pós-entrega | **Continua** (para todos, sem filtro). Base legal pretendida: legítimo interesse (99-plano). Convite a avaliar estendido ao balcão pelo material `Q-2`, visível a todos | ENT-14 (sugestão à E5) |
| S8, consentimento | **Muda:** texto v2 serve para pedido e para `Q-2`; não é perguntado em janela vermelha; o registro é feito pelo dono, fora do repositório | R12; R6 |
| S9/S10, recompra e inativos | **Continuam** só como estrutura. Código passa a `B-{PEÇA}` (99-plano) | R12; padrão único |
| Base antiga | **Mais restritiva:** nenhuma mensagem e nenhum pedido de consentimento até a S7 | R12 revisada |
| Conflito "avaliação se positivo" (nicho e Skill §9) | **Encerrado:** `niches/hamburgueria/followup.md`, linha 13, e a Skill §9 já dizem "pedir a todos, sem filtrar por satisfação e sem incentivo" (lidos nesta sessão) | — |
| Carga de atendimento | **Nova:** fórmula para C_ociosa (Art. 9) | ENT-12 Art. 4 |

## 2. Diagnóstico
Nível de evidência: **hipótese**. Nenhuma conversa nem registro foi observado.

- **Problema 1, H7 (balcão sem caminho para o delivery).** A maior parte dos clientes está no balcão (`DECLARADO`, resp. 2), e nada liga essa visita ao WhatsApp. Pegar telefone no caixa daria trabalho à atendente e geraria dado pessoal em papel. A conversa iniciada pelo cliente resolve as duas coisas: consentimento demonstrável e nenhum dado anotado.
- **Problema 2, H1 (fricção na entrada).** Área, taxa e horário não estão publicados. A área já é conhecida, então a primeira resposta pode tirar essa dúvida desde já.
- **Problema 3, HA (uma atendente para balcão e WhatsApp).** Uma retomada feita com fila no balcão piora os dois atendimentos. O follow-up precisa de uma regra simples de suspensão que a atendente aplique sem fazer conta (o semáforo).
- **Problema 4, R1/R17 (o pedido não vira dado).** Sem o código copiado exatamente e sem a origem declarada separada, nenhuma das três métricas que decidem pode ser calculada.
- **Problema 5, R12 (base sem prova).** A base antiga não pode receber nada. Uma base nova só se forma com "SIM" registrado.
- **Oportunidade:** todas as alavancas desta entrega custam zero em verba. O único custo é a impressão do material `Q-2` (PENDENTE) e minutos de atendimento, que o Art. 9 transforma em fórmula.

## 3. Dados utilizados
| Dado | Valor | Origem | Fonte | Período / consulta |
|---|---|---|---|---|
| Área | Vila Itaim, Jardim Romano, Vila Nova Itaim, Vila Seabra, Jardim Silva Teles, Vila Aymoré (grafias do dono) | DECLARADO | Dono, via Eliasaf (resp. 6) | 2026-12-12 |
| Localização dos bairros | Vila Seabra e Vila Nova Itaim não localizadas em base pública; Aymoré/Aimoré com variação de grafia | PÚBLICO (inconclusivo) | ENT-12 seção 3; ENT-13 | 2026-12-12 |
| Atendimento | Uma atendente responde a maior parte; pode acumular o balcão no pico | DECLARADO / HIPÓTESE | Resp. 10 | 2026-12-12 |
| Delivery próprio | ~30 pedidos; "por mês" é HIPÓTESE | DECLARADO / HIPÓTESE | Resp. 2 e 6 | — |
| Meta de ritmo | ~5 pedidos/dia na meta (150 ÷ 30) | ESTIMADO | ENT-12 Art. 4 | — |
| Capacidade de cozinha | Até 100 pedidos/h, a confirmar | DECLARADO | Resp. 5 | — |
| Ofertas | 10 hambúrgueres, R$ 25,90 a R$ 52,90; nenhum desconto, combo ou frete grátis | PÚBLICO / DECLARADO | Site; R10 | 2026-12-12 |
| Base antiga | Contatos guardados; autorização sem prova | DECLARADO (sem prova) | Resp. 11 | — |
| Nome | "Entre Irmãos Burguers" no site e no Instagram; grafia final pendente (D3) | PÚBLICO | `BUSINESS.md` | 2026-12-12 |
| Ferramenta do WhatsApp | App WhatsApp Business provável (confirmar pelo print P11) | HIPÓTESE | ENT-13 Art. 2 | — |
| **Recursos do app WhatsApp Business** | Saudação automática para novos clientes; ausência fora do horário; respostas rápidas ("atalhos para mensagens que você envia com frequência"); etiquetas para "organizar e filtrar conversas"; horário no perfil; QR codes e links curtos como pontos de entrada gratuitos; listas de transmissão só para "usuários qualificados em países selecionados". A página não informa limites numéricos | PÚBLICO | [Recursos do app WhatsApp Business](https://whatsappbusiness.com/pt-br/products/business-app-features/) | consulta 2026-12-12 |
| **Link com mensagem pré-preenchida** | Formato `https://wa.me/<número internacional>/?text=<texto codificado em URL>`; o texto aparece no campo de digitação e o cliente pode editar antes de enviar; número sem zeros, parênteses ou traços | PÚBLICO | [Central de Ajuda do WhatsApp, "Como usar o recurso de conversa em um clique"](https://faq.whatsapp.com/5913398998672934) | consulta 2026-12-12 |
| Gatilho da saudação (primeira mensagem ou após 14 dias sem conversa) e ausência agendável "fora do horário" (exige horário no perfil) | Só em fontes secundárias; **não verificado na Central de Ajuda** | não usado como base | — | busca de 2026-12-12 |
| Política do WhatsApp Business (opt-in, respeitar pedidos de parar, janela de 24 h, automação com caminho para humano) | Como na ENT-05 Art. 1 | PÚBLICO | [Política de Mensagens](https://whatsappbusiness.com/pt-br/policy/); [Getting opt-in](https://developers.facebook.com/docs/whatsapp/overview/getting-opt-in) | consulta 2026-12-12 (ENT-05; não reconsultada) |
| Política de avaliações do Google 7400114 | Proíbe incentivo, pedido seletivo e desencorajar avaliação negativa | PÚBLICO | ENT-04; ENT-14 | consulta 2026-12-12 |
| LGPD | Art. 7º, I (consentimento), V (procedimentos preliminares a pedido do titular), IX (legítimo interesse); art. 8º, §5º (revogação facilitada); art. 10 (legítimo interesse); art. 18 (oposição) | PÚBLICO | [Lei 13.709/2018](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm) (referência da Skill §14, verificada em 2026-12-12) | — |
| Bases legais pretendidas S0–S10 | Art. 7º, V (S0–S6); IX (S7); I (S9–S10); todas a validar pelo responsável | — | 99-plano rodada 0 | — |

## 4. Recomendações
| # | Recomendação | Plano de execução | Recursos | Nível de ação | Requer aprovação? |
|---|---|---|---|---|---|
| 1 | **Balcão → WhatsApp por QR `Q-2`:** a conversa é iniciada pelo cliente; o consentimento é pedido dentro dela, separado da compra; sem incentivo (R22) | Art. 3; AP-F6, AP-F7 | Dono (impressão, custo PENDENTE); equipe do caixa; copy **sem especialista ativo** | preparar_alteracao | sim |
| 2 | **Primeira resposta com os 6 bairros já** e versão que funciona sem taxa e horário | Art. 4 (`/oi`); AP-F2, AP-F3 | Dono; atendente | preparar_alteracao | sim |
| 3 | **Retomadas no mesmo turno com semáforo de atendimento** (verde/amarelo/vermelho); nenhuma retomada no vermelho (R6) | Art. 5 e 6; AP-F4, AP-F9 | Atendente | preparar_alteracao | sim |
| 4 | **"Como nos conheceu" v2 e `Ref` copiado exatamente no momento da confirmação**; pedido de fora da área contado com o `Ref` | Art. 7; AP-F5 | Atendente / caixa; tracking **sem especialista ativo** | preparar_alteracao | sim |
| 5 | **Pós-entrega S7 a todos os pedidos do canal próprio**, com link de avaliação só depois do Perfil verificado; convite no `Q-2` visível a todos | Art. 5 (S7); Art. 3 | Atendente; dono (Perfil, ENT-14 Art. 1) | preparar_alteracao | sim |
| 6 | **Consentimento v2**, com registro pelo dono fora do repositório | Art. 8 | Dono; atendente | preparar_alteracao | sim |
| 7 | **Base antiga parada:** nenhuma mensagem, nenhum pedido de consentimento e nenhum uso em lista ou público até S7 e validação (R12) | Art. 2 (SA) | Dono | recomendar | sim |
| 8 | **Recompra e inativos só como estrutura** (código `B-{PEÇA}`, semanas `HIPÓTESE`) | Art. 5 (S9, S10) | Dono | recomendar | sim |
| 9 | **Medir a carga por pedido** (cronometrar 5 conversas por turno) para alimentar C_ociosa | Art. 9; AP-F8 | Atendente | preparar_alteracao | sim |
| 10 | **Planilha de turno v2** (só contagens) | Art. 10; AP-F8 | Atendente | preparar_alteracao | sim |
| 11 | **Contatos do iFood fora de tudo** (R14); cartão `Q-1` não vai em pedido do iFood até a verificação dos termos | Art. 2 (S11) | — | recomendar | sim |

## 5. Justificativas
| # | Por que | Dados que sustentam | Alternativa descartada e motivo |
|---|---|---|---|
| 1 | Quem abre a conversa é o cliente, então o primeiro contato é atendimento. O "SIM" fica gravado na própria conversa, com data e hora, e o caixa não manipula telefone. O custo para a atendente é perto de zero, porque o QR trabalha sozinho | Resp. 2 e 10; doc. wa.me (2026-12-12); R12, R18 | (a) Caixa anota o telefone em papel ou planilha: dado pessoal fora de controle, consentimento verbal difícil de provar e mais tempo da atendente. (b) Desconto para quem pedir em casa: proibido (R10, R22) e favorece a canibalização |
| 2 | Cada dúvida respondida antes de ser feita tira um passo do funil (H1). A área já é conhecida | Resp. 6; ENT-12 rec. 4 | Esperar S2/S3 para lançar tudo junto: atrasa sem motivo |
| 3 | Uma retomada com fila no balcão faz a loja perder nos dois canais. Um semáforo de três cores funciona sem conta no pico | R6; ENT-12 HA | Retomar sempre: viola R6. Nunca retomar: desperdiça a recuperação no vale |
| 4 | `M-P1` ≠ `P-1`. Um caractere errado muda a origem paga e o CPP (VA2/VA3) | G3; 99-plano | Abreviar ou "corrigir" o código: atribuição errada sem como auditar |
| 5 | Pedir a todos, na mesma mensagem e sem condição, é a única forma compatível com a 7400114. O material do balcão estende o convite a quem nunca vai ter conversa no WhatsApp | ENT-14 (sugestão à E5) | Pedir só a quem elogiou: proibido (pedido seletivo) |
| 6 | Opt-in com o nome da empresa e o que a pessoa vai receber (Meta); consentimento demonstrável e revogável (LGPD, art. 8º) | ENT-05 seção 3 | Consentimento implícito pela compra: não é demonstrável |
| 7 | Consentimento declarado sem prova vale como sem consentimento. Até um pedido de consentimento seria disparo para contatos sem base | R12 revisada | Disparo "pedindo autorização": é mensagem iniciada pela loja sem base; vetado pela R12 |
| 8 | Recompra é mensagem iniciada pela loja, fora da janela: exige consentimento | Política; R12 | Texto promocional já pronto: antes da S7 não há para quem enviar |
| 9 | C_ociosa = mínimo de cozinha, entregas e atendimento. Sem medir o atendimento, a R6 não pode ser aplicada | ENT-12 Art. 4 | Supor um tempo fixo por pedido: número sem fonte |

## 6. Hipóteses
Todas as durações são `HIPÓTESE`. O período de festas (24/12–01/01) fica fora da base de leitura.

| Hipótese | Como testar | Métrica | Duração | Critério de sucesso |
|---|---|---|---|---|
| H7-F. O QR `Q-2` gera pedidos de delivery **incrementais** | `Ref Q-2` no registro + balcão diário nos mesmos dias da semana | Pedidos `Q-2` confirmados por semana; balcão (pedidos e valor) | 4 semanas | `Q-2` > 0 e crescendo, **sem queda do balcão** nos mesmos dias (R4) |
| HF1 (= H2). Uma retomada no mesmo turno aumenta a conversão | Semana base sem toques; depois, toques só em janela verde, nos mesmos dias da semana | Conversão conversa → pedido confirmado; recuperação por situação | 1 semana base + 2 semanas | Conversão acima da base, sem aumento de SAIR ou reclamações |
| HF2 (= H1). A primeira resposta com bairros reduz o abandono | Antes e depois de ativar `/oi` | % de conversas só sobre área/horário; conversão | 1 + 2 semanas | % cai e conversão sobe |
| HF4. O consentimento cresce pelos dois caminhos | Contar pedidos de consentimento e SIM por caminho (pedido × `Q-2`) | SIM ÷ perguntas, por caminho | 4 semanas | Base crescendo sem queixa; identificar o caminho mais eficiente |
| HF8 (= HA). O semáforo protege a conversão no pico | Conversão e mediana da 1ª resposta por cor de janela | Conversão em janelas vermelhas × verdes | 2 semanas | Sem queda da conversão no vermelho em relação à base |
| HR. O `Ref` sobrevive na maioria das conversas de anúncio e de QR | Planilha: conversas com e sem `Ref` | % com `Ref` | 2 semanas | Definido com a linha de base; se baixo, a origem declarada passa a pesar mais (R17) |
| HF3. O pós-entrega para todos aumenta as avaliações reais | Contagem semanal no Perfil, antes e depois do link | Avaliações novas ÷ pedidos próprios entregues | 4 semanas após o Perfil verificado | Mais avaliações, todas de clientes reais |

## 7. Riscos
| Risco | Probabilidade | Impacto | Mitigação |
|---|---|---|---|
| Atendente sobrecarregada no pico | alta | alto | Semáforo (Art. 6); no vermelho, só atendimento reativo; respostas rápidas; carga medida (Art. 9) |
| Canibalização: o cliente troca a visita pela entrega | média | alto | Convite "para os dias em que não der para vir"; sem incentivo (R22); coluna do balcão (R4) |
| Código abreviado ou trocado no registro | média | alto | Regra de cópia exata; checklist do caixa; conferência semanal de códigos fora do padrão |
| Cliente apaga o texto pré-preenchido e a conversa chega sem `Ref` | média | médio | Origem declarada separada (R17); HR |
| Pedido `Q-2` feito dias depois sem o código | alta | médio | Etiqueta "Q-2 balcão" na primeira conversa e regra de atribuição a validar (conflito 2) |
| Consentimento inválido (silêncio, "ok", condição para pedir) | média | alto | Só SIM claro; pergunta opcional e separada; versão do texto registrada |
| Uso da base antiga "porque autorizaram" | média | alto | SA fora de tudo; etiqueta de autorização só para SIM v2 |
| Pedido de avaliação seletivo na prática (pular quem reclamou) | média | alto | Exclusões só objetivas; S7 pulado no vermelho é contado e comparado com os pedidos entregues |
| Erro de área (bairro não localizado, divisa) | média | médio | `/fora` só depois de conferir com o dono; S13 (rua de referência) |
| Pedido de fora da área vindo de anúncio | média | médio | Contado com `Ref` e bairro informado: sinal de revisão da geografia (G3 item 2) |
| A saudação automática não dispara para quem já conversou (comportamento não verificado na fonte oficial) | média | baixo | `/oi` como resposta rápida, sempre disponível |
| Dados pessoais no celular da loja e em backups | média | médio | Registros do dono fora do repositório; o PGI recebe só contagens (R18) |

## 8. Indicadores
| Indicador | Tipo | Linha de base e origem | Meta | Prazo |
|---|---|---|---|---|
| Conversão conversa → pedido confirmado = pedidos confirmados (D1) vindos de conversa ÷ conversas iniciadas | negócio (**decide**) | sem dado; CONFIRMADO (caixa) ÷ contagem | acima da semana base | 2 semanas após ativar · HIPÓTESE |
| Pedidos de delivery `Q-2` confirmados por semana | negócio (**decide**) | 0 (`HIPÓTESE`: não existe caminho hoje) | > 0 e crescendo, sem queda do balcão | 4 semanas |
| Consentimentos registrados (SIM v2) por semana, por caminho | negócio (**decide**) | 0 demonstráveis (R12) | crescer | 4 semanas |
| Balcão: pedidos e valor por dia (freio) | negócio (freio) | sem dado (ENT-12 rec. 1) | ≥ base nos mesmos dias | contínuo |
| Mediana do tempo até a 1ª resposta (5 conversas por turno) | apoio | sem dado | abaixo da base | 2 semanas |
| Recuperação por situação = pedidos após toque ÷ conversas com toque | apoio | sem dado | > 0 e estável | contínuo |
| Taxa de oposição = SAIR ÷ pessoas que receberam S7 ou mensagem promocional | apoio (freio) | sem dado | ≤ limite que o dono definir · HIPÓTESE | contínuo |
| % de conversas de anúncio/QR com `Ref` | apoio | sem dado | definir com a base | 2 semanas |
| Pedidos de fora da área com `Ref M`/`Ref G` | apoio (sinal G3) | sem dado | 0 | semanal |
| Minutos em janela vermelha por turno | apoio (capacidade) | sem dado | medir | 2 semanas |
| Carga por pedido confirmado (min) | apoio (C_ociosa) | sem dado | medir | 2 semanas |
| Avaliações novas ÷ pedidos próprios entregues | apoio | Perfil não verificado | crescer, só clientes reais | 4 semanas após verificação |

## 9. Próxima ação
- **O quê:** o orquestrador submete esta ENT ao G4. No envio único ao dono (G3, item 4), acrescenta:
  - o print P11 (ferramenta do WhatsApp);
  - S2 (taxa), S3 (horários, atendentes, pico do balcão) e S9 (confirmação e pagamento);
  - D1 e D3;
  - a frequência máxima do consentimento;
  - os limiares do semáforo;
  - se há retirada no balcão;
  - o custo de impressão do `Q-2`.

  O responsável valida as bases legais pretendidas e o conflito 1.
- **Quem:** orquestrador, Eliasaf (G4), dono e responsável pelo PGI.
- **Depende de:** G4; S2, S3, S9, D1, D3 para preencher os campos; Perfil verificado (link de avaliação).
- **Quando:** nesta rodada. A semana base (HF1, HF2) usa 7 dias fora de 24/12–01/01.

## Lacunas
| Dado que falta | Impacto na recomendação | Quem pode fornecer |
|---|---|---|
| P11 (print): app WhatsApp Business ou app comum | Todos os AP-F dependem do app Business; no app comum não há saudação, ausência, respostas rápidas nem etiquetas | Dono |
| S2: taxa de entrega por bairro | `{taxa-S2}` em `/oi`, `/taxa`, resumo | Dono |
| S3: dias, horários, último pedido, atendentes, quem faz o caixa, pico do balcão | `{horário-S3}`; ausência; folga antes de fechar; L_j do Art. 9; quem faz o convite | Dono |
| S9: como o pedido é confirmado, formas de pagamento, se há pagamento antecipado | `/pag`; se S4 existe | Dono |
| D1: pedido confirmado = pago ou entregue | Momento do registro | Dono |
| D3: grafia do nome | Texto do consentimento (exigência da Meta) e todos os textos | Dono |
| Frequência máxima de novidades | Texto do consentimento v2 | Dono |
| Limiares do semáforo (fila no balcão, conversas aguardando) | Regra de suspensão | Dono + atendente |
| Retirada no balcão existe? | Variação de `/fora` | Dono |
| S7: onde está a base, formato, prova | Desbloqueio da base antiga | Dono; responsável (base legal) |
| Perfil verificado e link de avaliação | Link em S7 e no `Q-2` | Dono (ENT-14 Art. 1) |
| Tempos de preparo e entrega | `/tempo`; janela do S7 | Dono |
| S4: mais vendidos e itens além dos hambúrgueres | Sugestões na montagem | Dono |
| Localização de Vila Seabra e Vila Nova Itaim; rua de referência (S13) | Confiabilidade do `/fora` | Dono; orquestrador |
| Termos do iFood | `Q-1` em pedido do iFood | Dono / orquestrador |
| Custo de impressão do `Q-2` | Viabilidade do material | Dono |
| Comportamento da saudação para quem já conversou (fonte oficial) | Só eficiência (`/oi` cobre) | Conferir no app ao ativar |

## Dependências e conflitos
1. **R12 × contato antigo que volta a escrever por conta própria.** Interpretação desta entrega: R12 veta o **disparo** iniciado pela loja à base antiga, incluindo pedido de consentimento. Se um contato antigo inicia a conversa, ele é atendido como qualquer cliente (S0). Depois da confirmação, pode receber a mesma pergunta de consentimento v2 que todos recebem, dentro da conversa que ele abriu. Até lá, o "autorizou" antigo não vale. **Precisa de validação do responsável.** Se a leitura for mais restritiva, basta tirar o passo de consentimento para contatos já salvos antes de D0.
2. **Atribuição do `Q-2` em pedido feito dias depois** (tracking **sem especialista ativo**). Proposta:
   - o código presente na mensagem que abre o pedido sempre vale (um pedido, uma origem paga);
   - sem código no pedido, se a conversa tem a etiqueta "Q-2 balcão" aplicada no primeiro contato, o **primeiro** pedido de delivery desse contato em até 30 dias (`HIPÓTESE`) recebe `Q-2`, marcado como "Q-2 (etiqueta)", em coluna separada do `Ref` lido na mensagem;
   - depois disso, só a origem declarada.

   O orquestrador valida a janela e o rótulo.
3. **R6 × S4 (pagamento pendente em janela vermelha).** Esta entrega aplica a R6 de forma estrita: nenhum toque no vermelho, nem o de pagamento. Alternativa para o dono decidir: permitir só o toque 1 do S4 no vermelho, porque o pedido já está montado e ele leva menos de 1 minuto. Não recomendo sem a medição do Art. 9.
4. **E3 (Meta):** as conversas `M-L1` ("já conhece do balcão") chegam com a mesma promessa do `Q-2`. A resposta `/oi-balcao` serve aos dois. Pedidos de fora da área com `Ref M` alimentam a revisão de geografia (G3 item 2; ENT-13 AP-M2). A carga das conversas de anúncio entra no Art. 9.
5. **E4 (Google):** o link de avaliação em S7 e no `Q-2` depende do Perfil verificado (ENT-14 Art. 1). `G-` só chega se o site levar o código; senão, a origem é declarada (3 ou 4 na lista v2).
6. **Padrão único (99-plano):** `Q-2` (balcão), `Q-1` (embalagem) e `B-{PEÇA}` (base) estão dentro do padrão. Nenhum código novo foi criado.
7. **Copy e tracking sem especialista ativo (R23):** todos os textos são rascunho de referência para aprovação do dono.
8. **Canibalização (R4, R22):** o follow-up não controla a troca de balcão por entrega. Ela é medida pelo registro do balcão (ENT-12 rec. 1), que não é um artefato desta entrega.
9. **Chatbot (R20):** registrado só como desejo de fase futura. Nada aqui depende de ferramenta além do app WhatsApp Business.

## Aprovações necessárias (G4)
Nenhum registro `APR-` foi criado. Cada item vira aprovação escrita do dono, depois de Eliasaf no G4.

**Textos:**
- [ ] T1. Saudação e ausência (Art. 4, AP-F2).
- [ ] T2. Respostas rápidas `/oi` (versões "hoje" e "completa"), `/oi-balcao`, `/area`, `/taxa`, `/horario`, `/tempo`, `/pag`, `/cardapio`, `/fora`, `/resumo`, `/origem` (Art. 4 e 7).
- [ ] T3. Mensagens de retomada S1–S4 e S6, A e B (Art. 5).
- [ ] T4. Pós-entrega S7, com e sem link, e lista de frases proibidas (Art. 5).
- [ ] T5. Consentimento v2, `/novidades-ok`, `/sair-ok` (Art. 8), com a frequência máxima escolhida pelo dono.
- [ ] T6. Material `Q-2`: textos, QR do WhatsApp com texto pré-preenchido `Ref: Q-2`, convite a avaliar (Art. 3, AP-F6).
- [ ] T7. Roteiro do convite verbal no caixa (Art. 3, AP-F7).
- [ ] T8. Lista "como nos conheceu" v2 (Art. 7).

**Gatilhos e regras:**
- [ ] G-a. Intervalos e limites das retomadas: S1/S2 ~10–15 min, S3 ~5–10 min, S4 ~5 e ~15 min; no máximo 1 toque por conversa por turno (S4: 2) · HIPÓTESE.
- [ ] G-b. Semáforo e limiares (Art. 6).
- [ ] G-c. S7 ~30–60 min após a entrega, dentro do turno e de 24 h; exclusões só objetivas.
- [ ] G-d. Momento do consentimento (após a confirmação; no `Q-2`, após a resposta) e "não perguntar no vermelho".
- [ ] G-e. Regra de cópia exata do `Ref`, momento do registro (D1) e atribuição `Q-2` por etiqueta (conflito 2).
- [ ] G-f. Base antiga parada até a S7 (R12) e interpretação do conflito 1 (responsável).
- [ ] G-g. Estrutura S9/S10 (frequência e semanas HIPÓTESE), sem texto final.
- [ ] G-h. Etiquetas e planilha de turno v2 (AP-F4, AP-F8).
- [ ] Bases legais pretendidas (responsável): S0–S6 e SB art. 7º, V; S7 art. 7º, IX com avaliação de equilíbrio (art. 10) guardada pelo dono; S8–S10 art. 7º, I e art. 8º.

Nenhuma mensagem é enviada ou agendada pelo PGI. Quem envia é a equipe da loja, depois da aprovação escrita do dono.

---

## Artefatos

### Artefato 1. Regras do canal (app WhatsApp Business)
Continuam as regras da ENT-05 Art. 1 (política consultada em 2026-12-12). Aplicação nesta fase:

| Regra | Consequência |
|---|---|
| Só mensagens dentro de 24 h da última mensagem do cliente e dentro do horário (R5) | Todas as cadências de pedido (S1–S4, S6, S7) cabem nessa janela. Nada iniciado pela loja fora dela sem consentimento |
| Opt-in com o nome da empresa e o que a pessoa vai receber; respeitar todo pedido de parar | Art. 8 e Art. 11 |
| Automação permitida com caminho para um humano | Só saudação e ausência automáticas; o resto é humano |
| Link `wa.me` com `?text=` (Central de Ajuda, 2026-12-12) | QR do `Q-2` com texto pré-preenchido terminado em `Ref: Q-2`. O cliente pode editar o texto (HR) |
| Listas de transmissão: disponibilidade restrita (página oficial) | **Não usar** nesta fase. Nem com a base antiga (R12) nem antes da S7 |

### Artefato 2. Mapa de situações priorizado
Prioridade = receita potencial × probabilidade de recuperação × facilidade, com custo de atendimento como desempate · `HIPÓTESE` (sem volumes).

| Prio. | # | Situação | Base legal pretendida (validar) | Volume e origem | Cadência |
|---|---|---|---|---|---|
| 0 | S0 | Primeira resposta e atendimento | Art. 7º, V (o cliente iniciou para pedir) | PENDENTE (planilha) | Art. 4 |
| 1 | **SB** | **Cliente do balcão escaneou o `Q-2` e escreveu** | Art. 7º, V (pediu cardápio); consentimento coletado pelo art. 8º | PENDENTE | Art. 3: 1 resposta + 1 pergunta opcional; **sem retomada** |
| 2 | S4 | Pedido fechado, pagamento não concluído (só se a S9 indicar pagamento antecipado) | Art. 7º, V | PENDENTE | 2 toques, minutos |
| 3 | S3 | Iniciou o pedido e não confirmou | Art. 7º, V | PENDENTE | 1 toque, minutos |
| 4 | S2 | Perguntou, recebeu resposta e sumiu | Art. 7º, V | PENDENTE | 1 toque, minutos |
| 5 | S1 | Pediu cardápio e não pediu | Art. 7º, V | PENDENTE | 1 toque, minutos |
| 6 | S6 | Escreveu com a loja fechada | Art. 7º, V, só se < 24 h | PENDENTE | Ausência + 1 resposta na abertura |
| 7 | S7 | Pedido próprio entregue | Art. 7º, IX (legítimo interesse) + oposição por SAIR | PENDENTE | 1 mensagem, igual para todos |
| 8 | S8 | Pedido de consentimento | Coleta (art. 7º, I; art. 8º) | — | 1 pergunta opcional |
| 9 | S9 | Recorrente com SIM v2 | Art. 7º, I | 0 hoje | Semanas (estrutura) |
| 10 | S10 | Inativo com SIM v2 | Art. 7º, I | 0 hoje | 2 toques em semanas (estrutura) |
| — | **SA** | **Base antiga (contatos guardados sem prova)** | **Nenhuma demonstrável (R12)** | DECLARADO, sem número | **Fora:** nenhuma mensagem nem pedido de consentimento até a S7 |
| — | S11 | Clientes e contatos do iFood | Sem base (R14) | — | **Fora** |
| — | S12 | Fora da área ou pediu para parar | — | — | Resposta de encerramento; sem cadência |

Observação sobre SB: a conversa de quem escaneou o QR **não recebe retomada**. A pessoa está no balcão ou acabou de comer; insistir seria pressão. A recompra dela só vem por S9/S10, se responder SIM.

### Artefato 3. Fluxo balcão → delivery (`Q-2`)
**3.1 Material `Q-2`** (copy **sem especialista ativo**: rascunho de referência; formato cartão ou display, a decidir pelo dono)

Frente:
> **Hoje não dá pra vir? A gente leva.**
> Entregamos na Vila Itaim, Jardim Romano, Vila Nova Itaim, Vila Seabra, Jardim Silva Teles e Vila Aymoré.
> Aponte a câmera e chame no WhatsApp: [QR 1]
> Horário: {horário-S3} · Cardápio com preços: {LINK-CARDÁPIO}
> {NOME-D3} · Vila Itaim, Zona Leste · @entreirmaosburguers.oficial

Verso (ou rodapé), **só depois do Perfil verificado:**
> **Já provou? Conte como foi no Google.** Sua opinião, seja ela qual for, ajuda a vizinhança a conhecer a gente. [QR 2 ou link curto de avaliação]

- **QR 1:** `https://wa.me/{número-internacional}/?text=` com o texto codificado (formato da Central de Ajuda, 2026-12-12). Dois textos para o dono escolher:
  - A: `Oi! Peguei o cartão no balcão e quero o cardápio para pedir em casa. Ref: Q-2`
  - B: `Oi! Quero o cardápio de delivery. Ref: Q-2`
- **Sem** preço promocional, desconto, brinde, frete, "só hoje" ou "primeiro pedido" (R10, R22).
- **Antes do horário (S3):** imprimir sem a linha de horário ou com "consulte no WhatsApp". Não imprimir horário provisório.
- **Dois QR no mesmo material:** rotular cada um com clareza ("WhatsApp" e "Avaliar no Google"). Se o dono preferir um só, fica o QR 1, e o convite a avaliar aparece como texto + link curto.

**3.2 Convite verbal no caixa** (no máximo 10 segundos; nunca com fila, que é janela amarela ou vermelha; nesse caso, só entregar o cartão junto com o troco ou a comanda)
- A: "Sabia que a gente entrega aqui na região? Nesse cartão tem o QR do nosso WhatsApp, para os dias em que não der para vir."
- B: "Se um dia bater vontade e não der para sair de casa, chama a gente no WhatsApp por esse QR. A gente entrega nos bairros que estão aí."
- **O caixa não pede nem anota telefone, nome ou consentimento.** O consentimento acontece só no WhatsApp, se a pessoa escrever (R12, R18).
- **Proibido:** "pede em casa que sai mais barato", "ganha alguma coisa", insistir quando a pessoa recusa.

**3.3 Quando chega a mensagem com `Ref: Q-2`**
1. Aplicar a etiqueta **"Q-2 balcão"** (base da regra de atribuição; conflito 2).
2. Responder com `/oi-balcao` (Art. 4).
3. Se a pessoa já quiser pedir: fluxo S0 normal (Art. 7), com `Ref Q-2` no registro.
4. Se não for pedir agora: enviar a pergunta de consentimento v2 (Art. 8) **em mensagem separada**, só em janela verde.
5. **Sem retomada.** Silêncio = fim.

**3.4 Medição:** conversas `Q-2` por turno; SIM por caminho; pedidos `Q-2` confirmados (código lido ou etiqueta, em colunas separadas). Cartões entregues ≈ estoque inicial − estoque final da semana (`ESTIMADO`, sem contar um a um).

### Artefato 4. Primeira resposta e respostas rápidas
**Saudação automática** (se ativada no app; não dispensa o `/oi`):
> Oi! Aqui é da {NOME-D3}, Vila Itaim, Zona Leste. Já te respondo. Enquanto isso, o cardápio com preços está aqui: {LINK-CARDÁPIO}

**Ausência** (fora do horário; exige o horário no perfil, S3):
> Oi! Agora estamos fechados. Funcionamos {horário-S3}. Assim que abrirmos, respondemos sua mensagem.

**Respostas rápidas** (duas variações quando a mensagem se repete; preencher antes de usar):

| Atalho | Variação A | Variação B |
|---|---|---|
| `/oi` (versão **hoje**, funciona sem S2/S3) | Oi! Aqui é da {NOME-D3}. Entregamos na Vila Itaim, Jardim Romano, Vila Nova Itaim, Vila Seabra, Jardim Silva Teles e Vila Aymoré. Cardápio com preços: {LINK-CARDÁPIO}. Me diz seu bairro que eu já te passo a taxa e o tempo de agora. | Oi, tudo bem? Aqui é da {NOME-D3}, da Vila Itaim. A gente entrega em 6 bairros: Vila Itaim, Jardim Romano, Vila Nova Itaim, Vila Seabra, Jardim Silva Teles e Vila Aymoré. Qual é o seu? O cardápio está aqui: {LINK-CARDÁPIO} |
| `/oi` (versão **completa**, depois de S2 e S3) | Oi! Aqui é da {NOME-D3}. Entregamos na Vila Itaim, Jardim Romano, Vila Nova Itaim, Vila Seabra, Jardim Silva Teles e Vila Aymoré. Taxa: {taxa-S2}. Hoje atendemos até {último-pedido-S3}. Cardápio: {LINK-CARDÁPIO}. O que vai ser hoje? | (igual, com a ordem invertida: cardápio primeiro, depois área, taxa e horário) |
| `/oi-balcao` (`Ref: Q-2` ou `M-L1`) | Que bom te ver por aqui também! É o mesmo lanche do balcão, entregue na Vila Itaim, Jardim Romano, Vila Nova Itaim, Vila Seabra, Jardim Silva Teles e Vila Aymoré. Cardápio: {LINK-CARDÁPIO}. Quando quiser pedir, é só mandar aqui. | Oi! Obrigado por chamar. Para os dias em que não der para vir até a loja, a gente leva até você nesses bairros: Vila Itaim, Jardim Romano, Vila Nova Itaim, Vila Seabra, Jardim Silva Teles e Vila Aymoré. O cardápio está aqui: {LINK-CARDÁPIO} |
| `/area` | Entregamos na Vila Itaim, Jardim Romano, Vila Nova Itaim, Vila Seabra, Jardim Silva Teles e Vila Aymoré. Qual é o seu bairro? | Atendemos esses 6 bairros: Vila Itaim, Jardim Romano, Vila Nova Itaim, Vila Seabra, Jardim Silva Teles e Vila Aymoré. Me passa o seu que eu confirmo. |
| `/taxa` | Para o seu bairro a taxa é {taxa-S2}. O total com a entrega vai no resumo do pedido. | A entrega no {bairro} fica {taxa-S2}. |
| `/horario` | Funcionamos {dias-S3}, das {abertura-S3} às {fechamento-S3}. O último pedido é às {último-pedido-S3}. | Estamos abertos {dias-S3}. Pedidos até {último-pedido-S3}. |
| `/tempo` | Agora o tempo está em torno de {faixa dita pela cozinha neste momento}. | Neste momento a entrega está levando {faixa do momento}. Se mudar, eu te aviso. |
| `/pag` | Aceitamos {formas-S9}. {antes ou na entrega, S9}. | Pode pagar com {formas-S9}. |
| `/cardapio` | Cardápio completo com preços: {LINK-CARDÁPIO}. Pode montar por lá ou me dizer o que vai querer. | Te mando o cardápio: {LINK-CARDÁPIO}. Se quiser ajuda, me diz quantas pessoas vão comer. |
| `/fora` | Poxa, no seu bairro a gente ainda não entrega. Hoje atendemos Vila Itaim, Jardim Romano, Vila Nova Itaim, Vila Seabra, Jardim Silva Teles e Vila Aymoré. Obrigado por chamar! {Se houver retirada: "Se estiver por perto, dá para retirar na loja."} | Infelizmente o {bairro} ainda não está na nossa área. Obrigado pelo contato! {variação de retirada, se houver} |

**Regras:**
- `/tempo` usa sempre a faixa real que a cozinha informa no momento. Nunca reduzir o tempo para fechar o pedido.
- `/fora` encerra a conversa, sem retomada e sem indicar o iFood (R11, R21). Antes de usar, conferir se o bairro informado não é um dos 6 com outro nome ou uma rua de divisa. Na dúvida, perguntar a rua e consultar o dono.
- Pedido de fora da área com `Ref M-…` ou `Ref G-…`: anotar na planilha a contagem e o bairro informado, sem nome nem telefone. É o sinal de revisão da geografia (G3 item 2).
- Na montagem, sugerir só itens existentes (S4). Combo só depois da D5. Nenhum desconto (R10).

### Artefato 5. Cadências (formato `templates/lead-followup.md`)
**Regras comuns:**
- Ler a conversa inteira antes de cada toque.
- Nenhum toque se o cliente já pediu, disse "não" ou pediu para parar.
- Só no horário (R5), dentro de 24 h da última mensagem do cliente e **só em janela verde** (Art. 6).
- Nenhuma variação repetida na mesma conversa.
- No máximo 1 toque por conversa por turno (S4: 2).
- Nada nos últimos {folga-S3} minutos antes do último pedido.
- **Todos os intervalos e limites são `HIPÓTESE`.**
- **Como lembrar sem automação:** ao responder e ficar esperando, aplicar a etiqueta **"Aguardando cliente"**. A cada ~15 min em janela verde, filtrar essa etiqueta, aplicar o toque devido e trocar para **"Retomada feita"**. No fim do turno, limpar as etiquetas de espera.

#### S1. Pediu cardápio e não pediu
| Toque | Quando | Canal | Objetivo | Abordagem | Encerrar se |
|---|---|---|---|---|---|
| 1 | ~10–15 min sem resposta depois do cardápio | WhatsApp, mesma conversa | Levar ao pedido | Responder às dúvidas prováveis | Sem resposta no turno: fim |

- **Contexto:** recebeu o cardápio e ficou quieto.
- **Objetivo:** tirar a dúvida que provavelmente travou.
- **Abordagem:** informação útil + ajuda para escolher.
- **A:** "Conseguiu olhar o cardápio? Se ajudar: para o seu bairro a taxa é {taxa-S2}, e o tempo agora está em {faixa do momento}. Me diz o que te interessou que eu monto o pedido."
- **B:** "Ficou alguma dúvida no cardápio? Se for para mais de uma pessoa, me diz quantas que eu sugiro uma combinação com os lanches de hoje."
- **CTA:** responder com o pedido ou com a dúvida.

#### S2. Perguntou, recebeu resposta e sumiu
| Toque | Quando | Objetivo | Encerrar se |
|---|---|---|---|
| 1 | ~10–15 min depois da nossa resposta | Completar a informação | Sem resposta no turno |

- **Abordagem:** trazer um dado novo, nunca só "e aí?".
- **A:** "Completando sobre {assunto}: {informação complementar: taxa do bairro, composição do lanche ou tempo do momento}. Se quiser já pedir, o cardápio está aqui: {LINK-CARDÁPIO}."
- **B** (se a nossa resposta demorou): "Desculpa a demora! Sobre {assunto}: {resposta}. Quando quiser, é só mandar o pedido aqui."
- **CTA:** mandar o pedido.

#### S3. Iniciou o pedido e não confirmou
| Toque | Quando | Objetivo | Encerrar se |
|---|---|---|---|
| 1 | ~5–10 min sem resposta ao resumo, ou com um dado faltando | Destravar o ponto pendente | Sem resposta no turno, ou desistência |

- **A:** "Seu pedido está aqui comigo: {resumo}. Ficou faltando só {endereço / forma de pagamento / confirmar}. Quer que eu confirme?"
- **B:** "Vi que faltou {item pendente} para fechar. Se travou em alguma coisa (taxa, tempo, pagamento), me fala que eu resolvo."
- **CTA:** confirmar.

#### S4. Pagamento não concluído (só se a S9 indicar pagamento antecipado)
| Toque | Quando | Objetivo | Encerrar se |
|---|---|---|---|
| 1 | ~5 min depois dos dados de pagamento | Facilitar o pagamento | Pagou ou desistiu |
| 2 | ~15 min depois do toque 1 | Deixar a porta aberta e encerrar | Fim |

- **T1 A:** "Ainda não apareceu o pagamento por aqui. Se deu algum problema, também dá para pagar com {outra forma, S9}. Assim que confirmar, já mando para a cozinha."
- **T1 B:** "Conseguiu fazer o pagamento? Se preferir, te reenvio os dados: {dados, S9}."
- **T2 A:** "Vou deixar seu pedido em aberto. Quando quiser finalizar, é só me chamar aqui que eu retomo de onde paramos."
- **T2 B:** "Sem problema se mudou de ideia. Seu pedido fica aqui na conversa, caso queira retomar."
- **CTA:** pagar, ou chamar quando quiser. Sem prazo inventado e sem "últimas unidades".

#### S6. Escreveu com a loja fechada
| Toque | Quando | Encerrar se |
|---|---|---|
| Automática | Ausência | — |
| 1 | Na abertura seguinte, **só se** a mensagem do cliente tiver < 24 h e trouxer pergunta ou intenção de pedido | Sem resposta: fim |

- **A:** "Oi! Abrimos agora. Sobre sua mensagem: {resposta}. Cardápio: {LINK-CARDÁPIO}."
- **B:** "Boa noite! Respondendo o que você perguntou: {resposta}. Se quiser pedir, é só mandar aqui."

#### S7. Pós-entrega e avaliação (todos os pedidos do canal próprio)
| Toque | Quando | Para quem | Encerrar se |
|---|---|---|---|
| 1 | ~30–60 min depois da entrega confirmada, no mesmo turno. No vermelho, adiar para o próximo verde do turno; se cair fora do horário ou de 24 h, não enviar | **Todos** os pedidos próprios entregues. Exclusões só objetivas: cancelado ou não entregue; pediu para parar; fora da janela ou do horário | Sempre 1 mensagem |

- **A:** "Oi! Obrigado por pedir com a {NOME-D3} hoje. Se puder, conta como foi no Google; isso ajuda muito uma hamburgueria de família: {LINK-AVALIAÇÃO}. E se qualquer coisa no pedido não saiu certa, é só responder aqui."
- **B:** "Seu pedido chegou bem? Sua opinião, seja ela qual for, ajuda outras pessoas da região: {LINK-AVALIAÇÃO}. Algum problema com o pedido? Responde esta mensagem que a gente resolve."
- **Sem link** (Perfil não verificado): "Obrigado por pedir com a gente hoje! Se algo no pedido não saiu certo, é só responder aqui."
- **Frases proibidas:** "se gostou, avalie"; "5 estrelas"; "ganhe", "brinde", "desconto"; "antes de avaliar, fale com a gente"; qualquer pedido de avaliação feito só depois de resposta positiva.
- **Reclamação:** resolver como atendimento. A mensagem padrão não é retirada por causa da insatisfação.
- **Controle:** a planilha conta S7 enviados e S7 pulados por motivo (vermelho, fora da janela). Pulos concentrados em algum padrão são revistos.

#### S9. Recorrente (promocional; só com SIM v2 registrado; texto final depois da S7 e da D5)
| Toque | Quando | Encerrar se |
|---|---|---|
| 1 por ciclo | No máximo a frequência prometida no consentimento. Ponto de partida: 1 a cada 2 semanas, no máximo (HIPÓTESE). Depois, derivar da mediana de dias entre pedidos do mesmo cliente (ESTIMADO, quando houver dados) | SAIR, bloqueio, 2 envios seguidos sem interação → suspender |

- **Estrutura** (não é texto final): "{saudação} · {novidade real ou item autorizado (S4/D5)} · cardápio {LINK com `Ref: B-{PEÇA}`} · Para não receber mais, responda SAIR."
- Só em janela verde, fora do pico.

#### S10. Inativo (promocional; só com SIM v2 registrado)
| Toque | Quando | Encerrar se |
|---|---|---|
| 1 | ~4 semanas sem pedido próprio (HIPÓTESE; nicho: ~30 dias) | Pediu, SAIR, bloqueio |
| 2 | ~8 semanas sem pedido (HIPÓTESE) | Sem resposta: fim, até novo contato do cliente |

- **Estrutura:** "{saudação} · {novidade real, se houver} · cardápio {LINK com `Ref: B-{PEÇA}`} · SAIR." Proibido desconto, "sentimos sua falta, só hoje" ou escassez.

### Artefato 6. Semáforo de atendimento (R6 aplicada ao follow-up)
A atendente classifica a janela a cada ~15 min, sem fazer conta. Limiares a preencher pelo dono (`HIPÓTESE` até a S3):

| Cor | Condição (qualquer uma) | O que fica permitido |
|---|---|---|
| **Verde** | Ninguém na fila do balcão **e** no máximo {n1} conversas aguardando a 1ª resposta **e** cozinha cumprindo o tempo informado | Tudo: retomadas, S7, pergunta de consentimento, convite verbal |
| **Amarelo** | Fila de até {n2} pessoas, ou {n1+1} a {n3} conversas aguardando | Só responder quem escreveu, S7 já devido e entrega de cartão `Q-2` sem convite verbal. Retomadas e consentimento: **não** |
| **Vermelho** | Fila acima de {n2}, ou mais de {n3} conversas aguardando, ou a cozinha avisou tempo acima do informado | Só atendimento reativo, com respostas rápidas. **Nenhuma** retomada, S7 ou pergunta de consentimento (ver conflito 3 sobre S4) |

- Etiqueta na planilha: minutos em amarelo/vermelho por turno (estimativa da atendente).
- Pedido incremental em janela vermelha recorrente é sinal para E3/E4 (programação, ENT-13 AP-M6) e para o dono (S3).

### Artefato 7. Registro do pedido: "como nos conheceu" v2 e `Ref`
**Passo a passo do atendimento (S0):**
1. Primeira resposta (`/oi` ou `/oi-balcao`).
2. Dúvidas (respostas rápidas).
3. Montagem: só itens existentes, adicional oferecido uma vez, sem insistir.
4. **Resumo** (`/resumo`): "Confirmando seu pedido: {itens} · total {itens + taxa} · entrega em {endereço} · pagamento: {forma}. O tempo agora está em {faixa do momento}. Posso confirmar?"
5. **Origem** (`/origem`), logo depois do "sim". Nunca bloqueia o pedido; sem resposta = "não respondeu":
   > Pergunta rápida, pra gente saber o que funciona: como você conheceu a gente? Responde só com o número:
   > 1 Já comi no balcão da loja · 2 Cartão ou QR (balcão ou embalagem) · 3 Google: anúncio (patrocinado) · 4 Google: Maps ou busca normal · 5 Google: não sei qual · 6 Instagram: anúncio (patrocinado) · 7 Instagram: perfil ou post · 8 Indicação · 9 iFood · 10 Já pedia delivery daqui · 11 Outro
6. Pagamento (S9). Se ficar pendente: S4.
7. **Registro no caixa** no momento da D1 (pago ou entregue). Etiqueta "Pedido confirmado".
8. Consentimento v2 (Art. 8), só em janela verde e em mensagem separada.
9. Pós-entrega S7.

**Regra do `Ref` (G3):**
- **Copiar o código exatamente como chegou**, letra por letra, com hífen: `M-X1`, `M-V1`, `M-L1`, `G-X1`, `P-1`, `Q-1`, `Q-2`, `B-1`. `M-P1` (anúncio Meta, ângulo Prova) **não** é `P-1` (Perfil do Google). Nunca abreviar, completar ou "corrigir".
- O código vem da mensagem que abriu a conversa deste pedido. Se houver dois códigos na conversa do turno, registrar o da primeira mensagem com código no turno e anotar "2 códigos" na planilha. Regra a validar (tracking sem especialista ativo).
- Sem código: coluna `Ref` vazia. A origem fica só na coluna "origem declarada" (`DECLARADO`, R17). Nunca preencher o `Ref` a partir da resposta.
- Etiqueta "Q-2 balcão" sem código no pedido: coluna separada "Q-2 (etiqueta)", conforme o conflito 2.
- **Colunas do registro (sem nome nem telefone):** data · hora · canal · `Ref` (exato) · Q-2 (etiqueta) · origem declarada (nº da lista v2) · cliente novo no delivery (sim/não/não sabe) · valor · bairro · status.
- O registro do balcão por dia (pedidos e valor) é da ENT-12 rec. 1 e fica no mesmo caderno.

### Artefato 8. Consentimento v2: como pedir e registrar
- **Quando:** (a) depois da confirmação do pedido; (b) na conversa `Q-2`, depois do `/oi-balcao`. Sempre em mensagem separada, só em janela verde, no máximo uma vez por contato até haver resposta.
- **Texto (v2):**
  > Uma pergunta, sem compromisso: você quer receber novidades e o cardápio da {NOME-D3} aqui no WhatsApp? No máximo {frequência definida pelo dono}. Para parar, é só responder SAIR quando quiser. Se quiser, responde SIM. Se não, tudo certo: nada muda no seu atendimento.
- **Vale:** só afirmativa clara ("SIM", "quero"). **Não vale:** silêncio, emoji, "ok" ao resumo, pergunta respondida por outra pessoa, consentimento como condição de pedido.
- **`/novidades-ok`:** "Combinado! Você vai receber novidades da {NOME-D3} por aqui, no máximo {frequência}. Para parar, é só mandar SAIR."
- **Registro (do dono, fora do repositório):**
  - etiqueta **"Autorizou novidades v2"** na conversa (a própria conversa guarda texto, data e hora);
  - controle do dono com código do contato, data, caminho (pedido / `Q-2`), versão do texto e data de revogação;
  - ao PGI chegam só contagens. Se algum dia o dono enviar registros, eles entram apenas em `data/imports/` (R18).
- **Base antiga (SA):** contato salvo antes de D0 não recebe a etiqueta por já estar salvo. Só entra na base se ele próprio iniciar uma conversa e responder SIM ao v2 (conflito 1) ou se a S7 provar consentimento anterior validado pelo responsável.
- **iFood:** nunca (R14).

### Artefato 9. Carga de atendimento por pedido (para C_ociosa)
**Variáveis** (minutos de atendimento ativo; todas `HIPÓTESE` até medir):
- t_conv: tempo de uma conversa que não vira pedido (1ª resposta + dúvidas).
- t_ped: tempo adicional de uma conversa que vira pedido (montagem, resumo, origem, pagamento, registro, consentimento).
- t_toque: tempo de uma retomada.
- t_pós: tempo do S7.
- t_Q2: tempo de uma conversa `Q-2` sem pedido (resposta + consentimento).
- c: conversão conversa → pedido confirmado.
- r: retomadas por pedido confirmado.
- L_j: fração da hora em que a atendente está livre do balcão na janela j (S3).

**Fórmulas (`ESTIMADO` quando alimentadas com medições):**
- Carga por pedido confirmado (min) = t_ped + t_conv × (1 ÷ c) + t_toque × r + t_pós
- Carga na janela j (min/h) = conversas_j × t_conv + pedidos_j × (t_ped + t_pós) + toques_j × t_toque + conversas_Q2_j × t_Q2
- Folga de atendimento_j (min/h) = 60 × L_j − carga atual_j
- **C_ociosa_atendimento_j (pedidos/h) = folga_j ÷ carga por pedido**
- C_ociosa_j = min(cozinha livre_j, entregas livres_j, C_ociosa_atendimento_j) (ENT-12 Art. 4)

**Leitura qualitativa (sem números):** se L_j → 0 (atendente no balcão no pico), a folga e a C_ociosa_atendimento_j vão a zero, qualquer que seja a carga por pedido. É isso que o semáforo protege. Os valores de t_conv, t_ped, t_toque, t_pós, t_Q2, c, r e L_j só entram depois de medidos.

<!-- Orquestrador, 2026-12-12: exemplo numérico com entradas inventadas removido por decisão do G4 (Eliasaf), para não haver número sem origem. Ficam só as fórmulas. -->


**Como medir:** em cada turno, cronometrar 5 conversas escolhidas ao acaso (tempo ativo da atendente, sem nome nem telefone) e anotar se viraram pedido. Em 2 semanas saem as medianas de t_conv e t_ped. Respostas rápidas reduzem t_conv e t_ped; o efeito aparece na comparação antes e depois.

### Artefato 10. Planilha de turno v2 (só contagens; uma linha por turno)
| Data | Turno | Conversas iniciadas | com `Ref` / sem `Ref` | Só área/horário | Conversas `Q-2` | Pedidos confirmados vindos de conversa | Pedidos `Q-2` (código / etiqueta) | Toques S1/S2/S3/S4 | Pedidos após toque S1/S2/S3/S4 | S7 enviados / pulados (motivo) | Consentimento perguntado / SIM (pedido · `Q-2`) | SAIR | Fora da área (total · `Ref M` · `Ref G`) + bairros informados | Min em amarelo / vermelho | 5 conversas cronometradas (min; virou pedido s/n) | 1ª resposta (min) dessas 5 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

- Avaliações: contagem semanal no Perfil (`PÚBLICO`) ÷ pedidos próprios entregues (caixa).
- Recompra: só a partir dos registros do dono; ao relatório só o agregado.
- Leitura: recuperação conta só pedido confirmado (R1). Comparar sempre os mesmos dias da semana, fora de 24/12–01/01.

### Artefato 11. Histórico e encerramento
- **Palavras de parada:** "parar", "pare", "sair", "não quero", "chega", "não manda mais", "descadastrar", "remover", ou equivalente; também bloqueio ou denúncia percebidos.
  - **`/sair-ok`, uma única vez:** "Pronto, você não vai mais receber mensagens nossas. Se quiser pedir, é só chamar aqui."
  - Trocar a etiqueta para **"Não quer contato (SAIR)"** e anotar a data no controle do dono.
- **Depois do SAIR:** nunca mais mensagem iniciada pela loja, incluindo S7. Atendimento só se o cliente voltar a escrever.
- **"Não quero" durante um pedido:** encerrar com cordialidade, sem retomada.
- **Toda cadência tem fim.** Sem resposta = fim. Nunca reiniciar.
- **Pedido de exclusão de dados:** registrar e levar ao dono (`security.md`).

### Artefato 12. Alterações preparadas (nível 3; todas decisão do dono)
D0 = data em que o dono aplicar. "Antes" desconhecido = a verificar no print P11 ou com o dono. Se D0 for antes de 24/12, as leituras de D0 + 7 e D0 + 14 excluem 24/12–01/01 e são prolongadas.

| AP | Onde | Antes → depois | Motivo (ENT de origem) | Risco | Como desfazer | Indicador e verificação |
|---|---|---|---|---|---|---|
| AP-F1 | Número do WhatsApp do site | App em uso: a verificar (P11) → app WhatsApp Business, perfil com descrição "Vila Itaim, Zona Leste · entregamos em [6 bairros]", site e horário (depois da S3) | ENT-05 rec. 1; ENT-12 rec. 4; R20 | Migração do app comum exige backup das conversas | Voltar ao app anterior com o backup | Perfil com área em D0; % de conversas só sobre área em D0 + 14 |
| AP-F2 | App › Ferramentas: saudação e ausência | Sem mensagens automáticas (a verificar) → textos do Art. 4; ausência agendada fora do horário (depois da S3) | ENT-05 S6; H1 | Saudação percebida como robô | Desativar no app | S6 respondidos; mediana da 1ª resposta em D0 + 14 |
| AP-F3 | App › Respostas rápidas | Nenhuma (a verificar) → atalhos dos Art. 4, 5, 7, 8 e 11 | ENT-05 Art. 3; ENT-12 rec. 4 | Texto com placeholder não preenchido enviado ao cliente | Apagar o atalho | t_conv e t_ped (Art. 9) em D0 + 14 |
| AP-F4 | App › Etiquetas | Nenhuma (a verificar) → "Q-2 balcão", "Aguardando cliente", "Retomada feita", "Pedido confirmado", "Pós-entrega enviada", "Autorizou novidades v2", "Não quer contato (SAIR)", "Fora da área" | Art. 5, 7, 8, 11 | Etiquetas não usadas no pico | Apagar as etiquetas | % de pedidos com etiqueta "Pedido confirmado" ≈ registro do caixa em D0 + 7 |
| AP-F5 | Caderno/planilha do caixa | Registro atual: PENDENTE (S9) → colunas do Art. 7 (`Ref` exato, Q-2 por etiqueta, origem v2) | R1, R17; G3; ENT-12 rec. 1 | Mais tempo no caixa | Voltar ao registro anterior (não recomendado: sem medição) | Taxa de registro ≥ 95% (`HIPÓTESE`, ENT-13) e códigos fora do padrão = 0 em D0 + 7 |
| AP-F6 | Balcão: material `Q-2` | Nada (`HIPÓTESE`: H7) → cartão/display do Art. 3.1 (QR do avaliar só com Perfil verificado) | H7; ENT-12 rec. 3; ENT-14 sugestão à E5 | Canibalização; QR com número errado | Recolher o material | Conversas e pedidos `Q-2` e balcão nos mesmos dias em D0 + 28 |
| AP-F7 | Caixa: roteiro de convite | Nenhum → Art. 3.2, só em janela verde | H7; R22 | Insistência; fila mais lenta | Suspender o convite (manter só o cartão) | Conversas `Q-2` por semana; nenhuma queixa |
| AP-F8 | Planilha de turno | Rodada 0 (ENT-05 Art. 7), não ativada → v2 (Art. 10) | ENT-12 Art. 4; R6 | Preenchimento incompleto no pico | Voltar à v1 | % de turnos preenchidos em D0 + 7 |
| AP-F9 | Rotina da atendente | Sem regra → semáforo (Art. 6) com limiares do dono | R6; ENT-12 HA | Avaliação subjetiva da cor | Suspender o semáforo e as retomadas juntas | Conversão por cor em D0 + 14 |

---
**Fontes consultadas nesta entrega (2026-12-12):**
- [Recursos do app WhatsApp Business](https://whatsappbusiness.com/pt-br/products/business-app-features/), consultada em 2026-12-12.
- [Central de Ajuda do WhatsApp, "Como usar o recurso de conversa em um clique"](https://faq.whatsapp.com/5913398998672934), consultada em 2026-12-12.
- Citadas da ENT-05, com consulta de 2026-12-12 e não reconsultadas: [Política de Mensagens do WhatsApp Business](https://whatsappbusiness.com/pt-br/policy/); [Getting opt-in, Meta for Developers](https://developers.facebook.com/docs/whatsapp/overview/getting-opt-in).
- [Lei 13.709/2018 (LGPD)](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm), referência da Skill §14.
- Uma busca sobre o gatilho da saudação e o agendamento da ausência só trouxe fontes secundárias. Nenhuma foi usada como base: o comportamento fica "a conferir no app".

**Pontos do especialista para a validação antes do G4:**
1. **Conflito 1 (R12 × contato antigo que volta a escrever):** confirmar com o responsável se a pergunta de consentimento v2 pode ir a um contato antigo dentro de uma conversa que ele mesmo abriu. Se a leitura for mais restritiva, basta tirar o passo 8 para contatos salvos antes de D0.
2. **Conflito 2 (atribuição do `Q-2` por etiqueta):** a janela de 30 dias (`HIPÓTESE`) e a coluna separada "Q-2 (etiqueta)" são tracking sem especialista ativo. É preciso decidir qual rótulo esse dado recebe no consolidado: proponho não somar com o `Ref` lido na mensagem sem marcação.
3. **Conflito 3 (S4 no vermelho):** levar ao dono como escolha. Esta entrega aplica a R6 de forma estrita.
4. **Regra de dois códigos no mesmo turno** ("vale o primeiro com código"): conferir se é coerente com "um pedido, uma origem paga" do 99-plano.
5. **Lista "como nos conheceu" v2:** agora tem 11 opções, com "balcão" e "cartão/QR" separados. Conferir se atende E3 (`M-L1` × balcão) e E4 (anúncio × Maps × não sei) sem duplicar a planilha da ENT-13.
6. **Exemplo do Art. 9:** os números são ilustrativos (`HIPÓTESE` → `ESTIMADO`). Confirmar que não entram em nenhuma conta do consolidado. *(Orquestrador: exemplo removido no G4; ficam só as fórmulas.)*
7. **Gatilho da saudação (14 dias) e ausência agendada:** não foram verificados em fonte oficial. A entrega não depende deles, porque o `/oi` cobre.
8. **Conflito do nicho e da Skill §9 (rodada 0):** foi dado como encerrado porque os dois arquivos já trazem "pedir a todos". O orquestrador confere o `CHANGELOG.md`.
9. **Lacunas a incluir no envio único ao dono:** print P11, S2, S3, S9, D1, D3, frequência do consentimento, limiares do semáforo, retirada no balcão, custo de impressão do `Q-2`.

---

## Validação do orquestrador
Ver `03-validacao-G4.md`.
