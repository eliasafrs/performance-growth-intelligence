# Validação do orquestrador — ENT-13 (Meta) e ENT-14 (Google) — antes do G3

Data: 2026-12-12 · growth-orchestrator · rodada 1

## 1. Contas conferidas (todas batem)
| Entrega | Conta | Resultado |
|---|---|---|
| ENT-13 | 450 ÷ 32,90; 450 ÷ 5,90 | ≈ 13,7; ≈ 76,3 pedidos/mês para empatar (f = 1) |
| ENT-13 | 450 ÷ 120 | 3,75 (CPP para o Meta cobrir sozinho os +120) |
| ENT-13 | 450 ÷ 30 | ≈ 15/dia |
| ENT-13 | 450 ÷ (50 × 30/7) = 450 ÷ 214,3 | ≈ 2,10 (custo por conversa para sair do aprendizado) |
| ENT-13 | 3 × 32,90 = 98,70; 98,70 ÷ 15 | ≈ 6,6 dias (gatilho de zero pedido) |
| ENT-13 | 32,90 × (1 + 1/√5) = 32,90 × 1,447 | ≈ 47,6 (exemplo de leitura) |
| ENT-14 | 150 ÷ 32,90; 150 ÷ 5,90 | ≈ 4,56; ≈ 25,42 pedidos/mês para empatar |
| ENT-14 | 150 ÷ 30,4 | ≈ 4,93/dia |
| ENT-14 | 1/√4,56; 1/√10 | ≈ 0,47; ≈ 0,32 |
| ENT-14 | 10 × 32,90 ÷ 150 | ≈ 2,2 meses até N_min |
| ENT-14 | e^−2; e^−3 | ≈ 13,5%; ≈ 5,0% |
| ENT-14 | 2 × 32,90; 3 × 32,90; ÷ 150 | 65,80; 98,70; ≈ 0,44 e 0,66 mês |
| Conjunto | 13,7 + 4,56 | ≈ 18,2 pedidos/mês, igual a 600 ÷ 32,90 da ENT-12 Art. 3 (consistente) |

## 2. Cruzamento Meta × Google
| Verificação | Meta (ENT-13) | Google (ENT-14) | Resultado |
|---|---|---|---|
| **Mesma área** | 6 bairros; utilizáveis já: Vila Itaim e Jardim Romano; Vila Aymoré, Jd. Silva Teles e Vila Seabra inconclusivos; **Vila Nova Itaim não localizada** em bases de CEP | 6 bairros; Perfil e campanha só com os bairros localizados; 3 inconclusivos; Vila Nova Itaim tratada como termo protegido | **Consistente.** Unificar: Vila Nova Itaim = "não localizada" nas duas; pedir ao dono uma rua de referência por bairro e confirmar o CEP da loja (divergência 08190-360 × 08190-350, `PÚBLICO`, agregadores, 2026-12-12) → nova pergunta S13 |
| Homônimo | Achou "Rua Itaim" na Vila Seabra; "Itaim" nunca como local | I-bis ampliado (itaim, vila itaim, itaim paulista, vila nova itaim, vila nova, cachoeira, 6 bairros) | **Consistente**; o achado do Meta reforça a lista I-bis do Google |
| **Mesmo horário** | Programação só nas janelas com C_ociosa > 0, depois da S3 (AP-M6). No Meta, programar exige orçamento vitalício (API), com o mesmo valor por fórmula | Programação = horário da S3 menos janelas sem folga (AP-G10) | **Consistente.** Regra comum: **uma única tabela de janelas de veiculação**, definida depois da S3, usada pelos dois. A troca para vitalício no Meta é mudança de forma, não de valor (D7) |
| Período de festas | Marca 24/12–01/01 e prolonga a VA2 | Não citado | **Ajuste:** a regra do Meta passa a valer também para o Google. Nenhuma leitura de VA3 usa esses dias como base |
| **Código único por pedido** | `M-X{n}` (um por anúncio herdado), `M-V1`, `M-L1`, `M-A1`, `M-P1` | `G-X1` (campanha herdada), `G-B1`, `G-C1`, `G-A1`; `P-1` (Perfil) | **Sem colisão:** o prefixo de origem separa `M-A1` de `G-A1`. Um pedido tem uma única origem paga, a do código na mensagem (99-plano). **Atenção:** `M-P1` (anúncio Meta de prova) e `P-1` (Perfil do Google) são parecidos na transcrição manual → o caixa copia o código exatamente como chega, sem abreviar |
| Como o código chega ao caixa | Mensagem pré-preenchida do anúncio de WhatsApp (`page_welcome_message`) → pode ser `RASTREADO` (código) desde já | Depende de o site ler `utm_content` e pôr o código no WhatsApp; senão, só `DECLARADO` | **Assimetria registrada:** no início, o Meta pode ter atribuição por código e o Google, só declarada. Os relatórios separam as duas (R17) e não comparam CPP_M com CPP_G como se tivessem a mesma origem |
| Verba | Manter R$ 450 sem aumento (D7) | Manter R$ 150 sem aumento (D7) | **Consistente** com G1 e G2; total R$ 600; nenhum valor novo |
| Correção imediata × medir antes | Corrigir só o "evidente" (fora da área, iFood, lista sem prova, crença, oferta não autorizada) | Corrigir só o que protege; reestruturar depois de R9 | **Consistente** |
| Janela de leitura | Até N_min ou 28 dias | Até 8 semanas (N menor) | **Aceito:** a diferença vem da verba. As duas usam a mesma faixa 1/√N e o mesmo freio R4/R6 |
| Escala × capacidade | Nenhuma veiculação sem C_ociosa > 0; aumento só em fórmula (D8) | Idem; aumento só com impressões perdidas por orçamento > 0 | **Consistente** |
| ROAS × margem / rastreado × confirmado | Decide por CPP com `Ref` no caixa; conversa e "compras" da Meta nunca decidem | Conversões da conta viram secundárias; clique, ligação e rota nunca são pedido | **Consistente** |
| Oferta × autorização | Sem desconto, combo, frete grátis, urgência; preço só com vigência | Idem (R10) | **Consistente** |
| Comunicação × consentimento | Lista de clientes sem prova não vira público (AP-M4) | Não usa listas | **Consistente** |

## 3. Códigos novos: decisão do orquestrador (a aprovar no G3)
- **`X{n}` = peça herdada, anterior à auditoria.** No Meta, `n` numera anúncios (`M-X1`, `M-X2`…). No Google, `n` numera campanhas ativas (`G-X1`, e `G-X2` se houver mais de uma). Quando a peça herdada for substituída, o número não é reutilizado.
- **`G-X1` aprovado** dentro dessa definição (era o ponto 3 do especialista de Google).
- **`M-L1` aprovado:** anúncio pago com o ângulo "do balcão para casa". É diferente de `Q-2`, que é o material físico no balcão (orgânico). Se a mensagem trouxer um único código, vale esse código.

## 4. Conflito escalado: R7 × raio mínimo de 1 km no Meta
A R7 (aprovada no G2) exige raio inscrito na área. No Meta o raio mínimo é 1 km (`PÚBLICO`, Basic Targeting, consulta 2026-12-12), e ele pode não caber dentro dos bairros.
- (a) Não veicular a geografia que não couber.
- (b) Aceitar o raio mínimo com transbordo medido (bairro no registro), como **exceção explícita a R7**.
- (c) Pinos por bairro com exclusão das áreas de transbordo, se a interface permitir (a conferir na montagem).

**Recomendação do orquestrador:** tentar (c). Se a interface não permitir, (b) só para o pino da loja com o raio mínimo, desde que: pedido fora da área seja recusado com educação na primeira resposta (que já lista os 6 bairros) e cada pedido `Ref M` fora da área conte como gatilho de revisão. Evidência sobre quem é alcançado: "moram ou estiveram recentemente", portanto já existe transbordo de passantes (`PÚBLICO` secundário, ENT-13 §2 item 5). Decisão: Eliasaf e o dono.

## 5. Pontos menores (não bloqueiam)
1. **Atualizações da rodada 0 para a consolidação:** a Offline Conversions API foi descontinuada em maio de 2025 (ENT-13, `PÚBLICO`, changelog v20.0, via busca); o "ciclo de 7 dias" da ENT-03 vira leitura acumulada até N_min ou 28 dias.
2. **Divergências de documentação a conferir na montagem:** programação com orçamento diário na interface do Meta (secundárias dizem que pode); negativas e relatório de termos em campanha inteligente do Google; "Presença" na segmentação positiva da PMax. Até lá, valem as leituras mais restritivas das ENT.
3. **Fontes secundárias** (Jon Loomer, Madgicx, Search Engine Land, agregadores de CEP) estão rotuladas e só servem de apoio. A conta da ENT-13 §2, item 6 (custo por conversa ≤ R$ 2,10) depende de fonte secundária (Madgicx, Jon Loomer) e serve só de apoio à AP-M5. *(Corrigido no E7, ajuste 8 da auditoria.)*
4. **Sugestão do Google à E5:** convite para avaliar no material do balcão (`Q-2`), visível a todos. Vai no PED-15.
5. **Pedido único ao dono (S5):** juntar a lista do Meta (1 exportação + 11 prints) e a do Google (14 itens) num só envio, com S6, P-G1 e a nova S13.
