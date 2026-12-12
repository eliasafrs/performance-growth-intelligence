---
tipo: PLANO_CONSOLIDADO
cliente: entre-irmaos
data: 2026-12-12
rodada: 1
entregas: [ENT-entre-irmaos-20261212-11, ENT-entre-irmaos-20261212-12, ENT-entre-irmaos-20261212-13, ENT-entre-irmaos-20261212-14, ENT-entre-irmaos-20261212-15]
portoes: {G1: aprovado, G2: aprovado, G3: aprovado, G4: aprovado, G5: aprovado}   # G5 aprovado por Eliasaf em 2026-12-12; rodada 1 encerrada
auditoria: aprovado_com_ajustes   # quality-auditor (E7), 2026-12-12; 8 ajustes obrigatórios aplicados (97-auditoria-E7.md)
status_aprovacao: aprovado_G5   # aprovação da homologação (Eliasaf, 2026-12-12); ações externas seguem como decisão escrita do dono (D1–D8)
nivel_de_acao_maximo: solicitar_aprovacao   # nada é executado pelo PGI
---

# Plano estratégico: Entre Irmãos Burguer, delivery 5x (rodada 1 da homologação)

> Todos os números seguem `.claude/rules/data-integrity.md`. Fonte dos dados do dono: "dono, via Eliasaf, 2026-12-12" (`DECLARADO`). Nenhum dado é `CONFIRMADO` ainda. Financeiro, tracking e copy estão **sem especialista ativo**: o que depende deles é análise parcial, em fórmula ou como rascunho de referência.

## Resumo para o decisor
1. **Situação:** o balcão é o maior canal. O delivery próprio tem ~30 pedidos, "por mês" como `HIPÓTESE` (S1). O iFood está no 1º mês. R$ 600/mês (Meta 450 + Google 150; `DECLARADO` cada valor, soma `ESTIMADO`) rodam sem nenhuma medição de pedido confirmado.
2. **Gargalo:** demanda de delivery (provável, ENT-11). A cozinha declara até 100 pedidos/h (`DECLARADO`) e não limita a meta. A etapa exata, se faltam conversas ou conversão, ainda é ponto cego.
3. **Três ações mais importantes, todas sem verba nova:**
   - (a) registrar todo pedido confirmado com código de origem (`Ref`), valor e bairro, mais o balcão diário, e pôr `Ref` em todo anúncio ativo;
   - (b) auditar a verba atual (S5) e corrigir só o desperdício evidente, por decisão do dono;
   - (c) levar o cliente do balcão ao delivery (cartão `Q-2`) e publicar os 6 bairros em todos os canais.
4. **Impacto esperado:** a verba atual passa a ter custo por pedido medido. Para cobrir sozinha os +120 pedidos da meta (`ESTIMADO`: 5 × 30 − 30, com "30 por mês" `HIPÓTESE`, S1), a mídia precisaria de custo por pedido ≤ R$ 5 (`ESTIMADO`: 600 ÷ 120). Por isso a meta 5x depende principalmente das alavancas sem verba. Só contam pedidos com margem positiva (R24).
5. **Aprovações:** cada ação externa é **decisão do dono** (D7), por escrito. Nenhum aumento de verba é proposto: só por fórmula e como DECISÃO DO DONO (D8), depois de VA1–VA4 e V1–V6.

## Recomendação estratégica

1. **Diagnóstico** (ENT-11):
   - O produto vende presencialmente, mas o delivery não acontece.
   - H5 (dependência do iFood) está refutada; a capacidade da cozinha, refutada provisoriamente.
   - Prioridades: H6 (verba sem medição), H1 (fricção no canal próprio) e H7 (balcão sem caminho para o delivery).
   - Mensuração: não confiável. Não há ticket médio nem registro de pedidos com valor.

2. **Problema identificado:**
   - O cliente do balcão não tem caminho visível para pedir em casa (H7).
   - O canal próprio esconde área, horário e taxa (H1).
   - A verba roda sem saber se gera pedido, se cai nos 6 bairros ou se aparece para buscas do Itaim Bibi (H6).

3. **Oportunidade:**
   - As alavancas mais baratas são as que mais tocam o gargalo: balcão → delivery, publicar os 6 bairros, Business Profile e o `Ref` na verba atual.
   - **Margem por pedido de um lanche, antes de embalagem, entrega e taxa** (`ESTIMADO`, ENT-12 Art. 3):

     | Canal | Lanche | Conta | Margem |
     |---|---|---|---|
     | Próprio | Pão Nosso | 25,90 − 20,00 | ≥ R$ 5,90 |
     | Próprio | Mais Que Abundante | 52,90 − 20,00 | ≈ R$ 32,90 |
     | iFood | Pão Nosso | 25,90 × 0,70 − 20,00 | ≥ −R$ 1,87 |
     | iFood | Mais Que Abundante | 52,90 × 0,70 − 20,00 | ≈ R$ 17,03 |

   - 32,90 é o teto otimista (L_sup) da faixa, válido só se R$ 20 for o CMV do Mais Que Abundante (`HIPÓTESE`).
   - Origem dos números: preços `PÚBLICO` (site, 2026-12-12); custo de R$ 20 e comissão de 30% `DECLARADO` (resp. 4); "o maior lanche é o Mais Que Abundante", "CMV ≤ 20 em todo lanche" e "preço igual no iFood", `HIPÓTESE` (S2, S10).

4. **Estratégia recomendada** (ENT-12, tese aprovada no G2):
   - Medir o pedido confirmado por origem já, incluindo a verba atual.
   - Levar o cliente do balcão ao delivery em ocasiões novas, sem incentivo.
   - Tirar a fricção do canal próprio.
   - Usar o iFood como descoberta, sem promoção até a margem dele ser conhecida.
   - Avaliar a verba atual, sem aumentar. Ela só cresce, por decisão do dono, quando o custo por pedido medido ficar abaixo de CPP_max = M × f, com f = D2.

5. **Plano de execução:** ver "Plano priorizado" abaixo. Semanas 0–2: medição, pedido de dados (S5 e outros), área publicada, WhatsApp Business. Depois, Perfil, `Q-2`, correções de configuração, leitura da VA3 (≥ 14 dias de `Ref`) e decisão do dono (D7). A trajetória, como `HIPÓTESE`, está na ENT-12 Art. 4.

6. **Recursos necessários:**
   - Dono: decisões D1–D8; prints e exportações (S5); edição do Perfil.
   - Equipe do caixa e atendente: registro, respostas rápidas, semáforo.
   - Quem administra site e contas (S6).
   - Impressão do `Q-2`: custo PENDENTE.
   - Nenhuma verba nova.

7. **Indicadores de sucesso** (decidem):
   - pedidos de delivery confirmados com M > 0 por mês, contra 5 × B;
   - custo por pedido confirmado por origem paga (CPP_M, CPP_G) contra CPP_max_próprio, com faixa 1/√N;
   - margem por pedido por canal;
   - conversão conversa → pedido confirmado;
   - pedidos `Q-2`;
   - consentimentos registrados.

   Freio: pedidos totais e margem total da loja (balcão + delivery) ≥ base nos mesmos dias (R4). Alcance, CTR, conversas e "compras" das plataformas são só apoio.

8. **Riscos:**
   - canibalização do balcão;
   - atendente única sobrecarregada no pico;
   - subatribuição (cliente apaga o `Ref`);
   - "30" não ser por mês;
   - entregadores limitarem antes da cozinha;
   - iFood com margem ≤ 0 em lanches baratos;
   - base antiga usada sem prova de consentimento;
   - transbordo geográfico no Meta (raio mínimo de 1 km, `PÚBLICO`, Marketing API Basic Targeting, consulta 2026-12-12; ENT-13);
   - festas (24/12–01/01) distorcendo leituras.

   Mitigações em cada ENT e em "Conflitos resolvidos".

9. **Próximos passos:**
   - (1) aprovação do G5;
   - (2) envio único ao dono (lista em "Lacunas"), começando por S1–S3;
   - (3) dono decide D1 e AP-M1/AP-G15, e o registro começa (D0);
   - (4) quando a S5 chegar, novos PEDIDOS a E3/E4 para a VA1.

## Plano priorizado
Matriz do orquestrador: Prioridade = (Impacto × 2 + Urgência + Esforço + Custo) × confiança (alta 1,0; média 0,8; baixa 0,5). As notas de 1 a 5 são julgamento do orquestrador (pesos em calibração), não dados.

| # | Ação | Entrega de origem | I | U | E | C | Conf. | Prioridade | Nível de ação | Aprovação? |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | **Registro de pedido confirmado**: canal, valor, bairro, `Ref` copiado exatamente, origem declarada em coluna separada, "Q-2 (etiqueta)" separado (`ESTIMADO`), mais pedidos e valor do balcão por dia; planilha de turno v2 | ENT-12 rec. 1; ENT-15 Art. 7, Art. 10, AP-F5, AP-F8; ENT-14 AP-G15 | 5 | 5 | 4 | 5 | alta | 24,0 | preparar_alteracao | sim (D1) |
| 2 | **Envio único ao dono** com S1–S13, S5 de Meta (1 exportação + 11 prints) e Google (14 itens), P-G1, P11, D1–D8 e demais lacunas, em lotes de no máximo 3 perguntas, começando por S1–S3 | ENT-11 rec. 3–4; ENT-13 Art. 2; ENT-14 Art. 3; ENT-15 §9; G3 item 4 | 5 | 5 | 4 | 5 | alta | 24,0 | recomendar | não (pedido de dados) |
| 3 | **`Ref` em todo anúncio ativo**: `M-X{n}` por anúncio Meta (mensagem pré-preenchida); `G-X1` e `P-1` no Google e no Perfil (pelo site, se ele levar o código) | ENT-13 AP-M1; ENT-14 Art. 5, AP-G3 | 4 | 5 | 4 | 5 | alta | 22,0 | preparar_alteracao | sim (D7) |
| 4 | **VA1: auditoria da verba atual sobre a S5 e correção só do desperdício evidente** (geografia fora dos 6 bairros, Itaim Bibi, destino iFood, objetivo de alcance, públicos proibidos, oferta não autorizada; PMax ou campanha inteligente sem controle → pausa). Verba mantida (R$ 450 + R$ 150), sem aumento | ENT-13 Art. 1, AP-M2/3/4/7; ENT-14 Art. 2, Art. 4, AP-G5 a AP-G13; ENT-12 rec. 2 | 4 | 4 | 3 | 5 | média | 16,0 | preparar_alteracao | sim (D7) |
| 5 | **Publicar os 6 bairros** no site, no perfil do WhatsApp, no Instagram e no Business Profile; horário depois da S3, taxa depois da S2 | ENT-12 rec. 4; ENT-15 AP-F1; ENT-14 AP-G2 | 3 | 4 | 5 | 5 | média | 16,0 | recomendar | sim |
| 6 | **App WhatsApp Business configurado**: respostas rápidas (`/oi` versão "hoje", `/oi-balcao`, `/area`, `/fora`, `/resumo`, `/origem`…), etiquetas, saudação e ausência | ENT-15 Art. 4, AP-F1 a AP-F4 | 3 | 3 | 4 | 5 | média | 14,4 | preparar_alteracao | sim |
| 7 | **Business Profile completo** (híbrida provável, área = bairros localizados, `Ref P-1`), antes de reconfigurar a pesquisa paga (R9) | ENT-14 Art. 1, AP-G1 a AP-G4; ENT-12 rec. 5 | 3 | 3 | 4 | 5 | média | 14,4 | preparar_alteracao | sim |
| 8 | **Balcão → delivery com o cartão `Q-2`** (QR para o WhatsApp com `Ref: Q-2`, convite verbal só em janela verde, sem incentivo). Impressão só depois de D3 e S13; horário depois da S3 | ENT-15 Art. 3, AP-F6, AP-F7; ENT-12 rec. 3 | 4 | 3 | 3 | 4 | média | 14,4 | preparar_alteracao | sim |
| 9 | **iFood sem cupom, promoção ou anúncio** até haver M_iFood > 0 por item; não levar ao iFood o cliente do canal próprio | ENT-12 rec. 6; R21 | 2 | 3 | 5 | 5 | média | 13,6 | recomendar | sim (D4) |
| 10 | **Semáforo de atendimento e retomadas no mesmo turno** (1 toque por conversa; S4: 2; nenhum toque no vermelho, inclusive de pagamento, até medir a carga por 2 semanas) | ENT-15 Art. 5, Art. 6, AP-F9; G4 item 4 | 3 | 2 | 4 | 5 | média | 13,6 | preparar_alteracao | sim |
| 11 | **Trava de gasto na conta Meta** (limite = gasto acumulado + verba do período aprovada; fórmula, nenhum valor proposto) | ENT-13 AP-M9 | 2 | 3 | 4 | 5 | média | 12,8 | preparar_alteracao | sim |
| 12 | **Pós-entrega a todos os pedidos próprios** (S7), com link de avaliação só depois do Perfil verificado; convite no `Q-2` | ENT-15 Art. 5 (S7); ENT-14 Art. 1 item 18 | 2 | 2 | 4 | 5 | média | 12,0 | preparar_alteracao | sim |
| 13 | **Consentimento v2** (só SIM claro, mensagem separada, janela verde; registro do dono fora do repositório) | ENT-15 Art. 8; G4 item 2 | 2 | 2 | 4 | 5 | média | 12,0 | preparar_alteracao | sim (base legal: responsável) |
| 14 | **Consolidar o Meta em 1 campanha / 1 conjunto / 2–4 anúncios** com o mesmo valor total | ENT-13 AP-M5 (limiar de aprendizado `PÚBLICO` secundário; conferir na Central de Ajuda antes da D7) | 2 | 2 | 3 | 5 | baixa | 7,0 | preparar_alteracao | sim (D7) |

**Após coleta de dados** (dependem de dado ausente; não priorizadas agora):

| Ação | Entrega de origem | Depende de |
|---|---|---|
| Programação por janelas com C_ociosa > 0, numa tabela única para Meta e Google (no Meta, orçamento vitalício com o mesmo valor por fórmula) | ENT-13 AP-M6; ENT-14 AP-G10; G3 item 4 | S3 |
| Geografia fina do Meta: opção (c), pinos por bairro excluindo transbordo; se a interface não permitir, (b) só no pino da loja, registrada como exceção à R7 | ENT-13 AP-M2; G3 item 2 | S13, conferência na interface |
| Leitura VA3 (manter, corrigir ou pausar parte) e decisão do dono D7 | ENT-13 Art. 3; ENT-14 Art. 6 | ≥ 14 dias de `Ref`, fora de 24/12–01/01 |
| Reconfiguração do Google em Pesquisa (B/C/A, frase e exata, "Presença", CPC manual, mesmo orçamento) | ENT-14 Art. 7, AP-G14 | R9 (Perfil) e VA1 |
| Cardápio completo com o que já existe | ENT-12 rec. 7 | S4 |
| Combos só como teste, sem desconto | ENT-12 rec. 8 | S2, S4, D5 |
| Recompra e inativos (S9/S10) | ENT-15 Art. 5 | S7 e consentimentos v2 |
| Aumento de verba: **DECISÃO DO DONO**, só pela fórmula Verba_mês ≤ min(V_autorizada; CPP_max_próprio × Σ_j C_ociosa_j; capacidade financeira do dono) | ENT-12 Art. 6; ENT-13 Art. 8; ENT-14 Art. 9 | VA1–VA4, V1–V6, S2, S3, D2, D8 |

## Conflitos resolvidos
- **Verba sem medição × "nenhuma verba antes de medir" (rodada 0)** → a verba atual é avaliada por VA1–VA4, sem aumento. Verba nova segue V1–V6. Toda mudança é decisão do dono (D7, D8) → G1 e G2 (Eliasaf, 2026-12-12).
- **Escala × capacidade** → nenhuma mídia nem retomada em janela sem C_ociosa > 0 (R6). Tabela única de janelas depois da S3. Semáforo em tempo real (ENT-15). Cozinha não limita (`DECLARADO` 100/h contra ~5 pedidos/dia na meta, `ESTIMADO` 150 pedidos ÷ 30 dias). Atendimento e entregadores ainda abertos.
- **ROAS × margem** → decide o custo por pedido confirmado contra CPP_max = M × f. Antes da S2 e da D2, a leitura usa limites assimétricos: 5,90 e 32,90 por pedido de um lanche, `ESTIMADO`.
- **Relação R$ 20 por pedido × CPP** → 600 ÷ 30 = R$ 20 é relação, não custo por pedido (R16).
- **Volume × margem total (canibalização)** → freio no total da loja (R4). Balcão → delivery só em ocasião nova e sem incentivo (R22).
- **Oferta × autorização** → só os 10 hambúrgueres a preço do site, com vigência confirmada pelo dono. Nada de desconto, combo, frete grátis, urgência ou escassez (R10). Combo só depois da D5.
- **Rastreado × confirmado** → conversa, clique, ligação, rota e "compras" da plataforma nunca são pedido (R1). Atribuição separa `Ref` (RASTREADO), etiqueta `Q-2` (`ESTIMADO`) e origem declarada (DECLARADO) (R17).
- **Comunicação × consentimento** → base antiga parada, inclusive para pedido de consentimento, até a S7 (R12). Contato antigo que abre a conversa sozinho é atendido normalmente e recebe a pergunta v2; base legal a validar pelo responsável (G4 item 2).
- **R7 × raio mínimo de 1 km no Meta** (`PÚBLICO`, Marketing API Basic Targeting, consulta 2026-12-12; ENT-13) → opção (c); se a interface não permitir, (b) só no pino da loja, como exceção registrada à R7, com pedido de fora da área como sinal de revisão (G3 item 2).
- **R9 × correção imediata no Google** → corrigir o que protege já; reestruturar só depois do Perfil (ENT-14).
- **Códigos** → `X{n}` = peça herdada (Meta por anúncio, Google por campanha, incluindo `G-X1`); `M-L1` = anúncio balcão → casa; `Q-1`/`Q-2` = cartões. Um pedido, uma origem paga; o caixa copia o código exatamente (`M-P1` ≠ `P-1`) (G2, G3).
- **Atribuição diferente entre Meta e Google no início** → o Meta pode ter código desde já; o Google só com o site levando o código, senão só declarado. CPP_M e CPP_G não são comparados como se tivessem a mesma origem (02-validacao-G3).
- **Pagamento pendente no vermelho** → nenhum toque até medir a carga por 2 semanas; decisão final do dono (G4 item 4).
- **Mesma métrica, números diferentes** → janelas de leitura diferentes (Meta até N_min ou 28 dias; Google até 8 semanas; prazos `HIPÓTESE`, D-G4) por causa da verba. Mesma faixa 1/√N e mesmo freio. Festas fora da base nos dois canais (G3 item 4).
- **Atualizações da rodada 0** → a Offline Conversions API foi descontinuada em maio de 2025 (`PÚBLICO`, changelog v20.0 da Marketing API, via busca, 2026-12-12). O "ciclo de 7 dias" da ENT-03 vira leitura acumulada até N_min ou 28 dias (ENT-13).

## Lacunas e próximas perguntas ao cliente
Envio único, em lotes de até 3 perguntas, na ordem abaixo. Textos completos em `OPEN-QUESTIONS.md`, ENT-13 Art. 2 e ENT-14 Art. 3.

| Dado | Por que importa | Bloqueia o quê |
|---|---|---|
| **S1**: pedidos por canal no último mês; unidade dos "30" | Linha de base B da meta | Meta numérica; trajetória |
| **S2**: custos por pedido (CMV, embalagem, entrega, maquininha), taxa por bairro, o que os 30% do iFood incluem | Margem e CPP_max | Regra de decisão definitiva (VA3), `/taxa` |
| **S3**: dias, horários, entregadores e atendentes no pico; o que cobrem os 100/h | Capacidade real, C_ociosa | Programação, ausência, horário publicado, semáforo |
| **S5**: exportações e prints Meta (E1, P1–P11) e Google (14 itens) | Auditoria da verba atual | VA1 e todo "antes" das alterações |
| S6: quem administra contas, site e Perfil | Quem aplica e exporta | Execução pelo dono |
| S7: onde está a base e a prova de consentimento | LGPD | Base antiga e recompra |
| S8 / D6: o iFood entra na meta? Prazo de 3 meses? | Define B | Meta |
| S9: fluxo do pedido no WhatsApp, pagamento | Funil de atendimento | `/pag`, retomada S4 |
| S4: itens além dos hambúrgueres e preços | Ticket e margem | Cardápio, combos |
| S10: preço no iFood | M_iFood | D4 |
| S13: rua de referência de cada bairro (sobretudo Vila Nova Itaim) e CEP da loja | Geografia de Meta, Google e Perfil | AP-M2, AP-G2, AP-G6; impressão do `Q-2` |
| P-G1: retirada e consumo no local? | Tipo de empresa no Perfil, `/fora` | AP-G1 |
| P11: app WhatsApp Business ou comum | Recursos usados na ENT-15 | AP-F1 a AP-F4 |
| D1 (pedido confirmado), D2 (f e margem mínima), D3 (grafia do nome), D5 (combos) | Contagem, teto, textos | Registro, CPP_max, `Q-2`, textos |
| Frequência do consentimento; limiares do semáforo; custo de impressão do `Q-2` | Textos e regras da ENT-15 | Consentimento v2, semáforo, `Q-2` |
| S11, S12 | Marca; período de comparação | Consistência; leitura de séries |
| Termos do iFood | Material `Q-1` em pedido do iFood (R14) | `Q-1` no iFood |

## Experimentos propostos
Durações são `HIPÓTESE`. Cada experimento é registrado em `history/` com hipótese, métrica, duração, investimento, critério, resultado e conclusão. Festas fora da base.

| Hipótese | Métrica principal | Duração | Investimento | Critério de sucesso | Origem |
|---|---|---|---|---|---|
| T0 / HR: o registro e o `Ref` funcionam | Taxa de registro; % de conversas com `Ref` | 2 semanas | zero | ≥ 95% (`HIPÓTESE`) | ENT-13; ENT-15 |
| H6-M / T1: o Meta corrigido gera pedido com CPP ≤ CPP_max_próprio | CPP_M com `Ref M` | ≥ 14 dias, até N_min ou 28 dias | parte dos R$ 450 atuais (nenhum valor novo) | Abaixo do limite inferior fora da faixa 1/√N | ENT-13 Art. 3, Art. 6 |
| HL / T2: o ângulo "do balcão para casa" (`M-L1`) tem CPP menor que o ângulo vizinhança (`M-V1`) | CPP por `Ref` | 2 × N_min × CPP_obs ÷ gasto diário (recalcular com o T1) | parte dos R$ 450 | CPP_L < CPP_V fora das faixas, balcão sem queda | ENT-13 |
| HG6: a campanha Google atual (`G-X1`) gera pedido com CPP ≤ CPP_max | CPP_G com `Ref G` | ≥ 2 e até 8 semanas | os R$ 150 atuais | Abaixo da faixa; gatilho de zero pedido e teto absoluto | ENT-14 Art. 6 |
| HG1: o Perfil completo gera pedidos `P` | Pedidos `Ref P-1` | 4 semanas | zero | > 0 e crescendo | ENT-14 |
| H7-F: o `Q-2` gera pedidos de delivery incrementais | Pedidos `Q-2` (código e etiqueta separados); balcão nos mesmos dias | 4 semanas | impressão (custo PENDENTE) | `Q-2` > 0 e crescendo, sem queda do balcão | ENT-15; ENT-12 |
| HF2 / H1: primeira resposta com bairros reduz o abandono | % de conversas só sobre área/horário; conversão | 1 + 2 semanas | zero | % cai e conversão sobe | ENT-15; ENT-11 |
| HF1: uma retomada no mesmo turno aumenta a conversão | Conversão conversa → pedido confirmado | 1 semana base + 2 semanas | zero | Acima da base sem aumento de SAIR | ENT-15 |
| HF8: o semáforo protege a conversão no pico | Conversão por cor de janela | 2 semanas | zero | Sem queda no vermelho contra a base | ENT-15 |
| HF3: pós-entrega a todos aumenta avaliações reais | Avaliações novas ÷ pedidos próprios entregues | 4 semanas após o Perfil verificado | zero | Mais avaliações reais | ENT-15; ENT-14 |

## Aprovações necessárias
Nenhum registro `APR-` foi criado. Cada item é aprovado por escrito pelo dono (modelo em `clients/_template/history/approvals/`). Execução segue bloqueada na Fase 1, mesmo com aprovação.

- [ ] **D1:** definição de pedido confirmado (pago ou entregue). Registro no caixa com as colunas da ENT-15 Art. 7 e o balcão diário. Quem executa: equipe do caixa.
- [ ] **D7, AP-M1:** em cada anúncio Meta ativo, mensagem pré-preenchida "a verificar na S5" → texto terminado em `Ref: M-X{n}`. Quem executa: dono ou gestor (S6).
- [ ] **D1, AP-G15:** coluna `Ref` + valor + bairro no registro do caixa (ENT-14 Art. 10). Quem executa: equipe do caixa.
- [ ] **D7, AP-G3:** `utm_content=P-1` nas URLs do Perfil (ENT-14 Art. 1, item 11). Quem executa: dono.
- [ ] Mudança no site para ler `utm_content` e pôr `Ref: G-…`/`P-1` no texto do WhatsApp (ENT-14 Art. 5; S6; tracking sem especialista ativo). Sem ela, `G-X1` fica só `DECLARADO`. Quem executa: quem administra o site.
- [ ] **D7:** manter Meta R$ 450 e Google R$ 150 por mês, sem aumento, enquanto VA1–VA4 rodam.
- [ ] **D7:** AP-M2/3/4/7 e AP-G5 a AP-G13, cada uma só se a VA1 achar o problema; antes → depois a preencher com os prints da S5.
- [ ] Publicar os 6 bairros nos canais. Edição do Perfil AP-G1 a AP-G4 (com P-G1).
- [ ] App WhatsApp Business: AP-F1 a AP-F4 e textos T1–T8 da ENT-15 (rascunhos; G4 aprovado por Eliasaf).
- [ ] Material `Q-2` (AP-F6) e convite no caixa (AP-F7), depois de D3 e S13.
- [ ] Gatilhos G-a a G-h da ENT-15, incluindo o semáforo com limiares do dono.
- [ ] AP-M9: trava de gasto na conta Meta (fórmula).
- [ ] AP-M5: consolidação do Meta com o mesmo valor total.
- [ ] Parâmetros `HIPÓTESE`: N_min = 10, k = 3 (Meta) / k e prazo D-G4 (Google), s = 20%, taxa de registro ≥ 95%.
- [ ] **Responsável:** bases legais pretendidas (art. 7º, V / IX / I), avaliação de equilíbrio do legítimo interesse (S7) e conflito 1 da ENT-15.
- [ ] D2, D3, D4, D5, D6.
- [ ] **D8, DECISÃO DO DONO:** qualquer aumento de verba, só pela fórmula, depois de VA1–VA4 e V1–V6.

## Especialistas sem agente ativo
- **Tracking (Fase 2):** registro, `Ref`, UTM, leitura de `utm_content` pelo site, Conversions API futura. Análise parcial do orquestrador e dos especialistas de mídia.
- **Copy (Fase 2):** todos os textos de anúncios, Perfil, WhatsApp e `Q-2` são rascunho de referência.
- **Financeiro (Fase 3):** margem, CPP_max e teto de verba só em fórmula e faixa.
- **CRO e analytics (Fase 2), CRM e vendas (Fase 3):** sem atuação nesta rodada.
- **Competitor-research (Fase 5):** a etapa 2 (concorrência) não foi executada. Este plano não traz nenhuma afirmação sobre concorrentes (ENT-12 §1).
