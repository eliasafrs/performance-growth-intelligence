# Validação do orquestrador: ENT-15 (follow-up), antes do G4

Data: 2026-12-12 · growth-orchestrator · rodada 1

## 1. Contas
| Conta | Resultado |
|---|---|
| 150 ÷ 30 | 5 pedidos/dia na meta, igual à ENT-12 Art. 4 ✓ |
| Art. 9: fórmulas de carga e C_ociosa_atendimento | Coerentes com ENT-12 Art. 4 ✓ |

O exemplo numérico do Art. 9 (entradas inventadas) foi **removido da ENT-15 por decisão do G4** (Eliasaf, 2026-12-12). Ficam só as fórmulas.

## 2. Cruzamento com a ENT-12, a ENT-13 e a ENT-14
| Verificação | Resultado |
|---|---|
| Comunicação × consentimento | **Ok.** Base antiga parada, inclusive para pedido de consentimento (R12). Consentimento só por SIM claro, pedido em mensagem separada. Nada de listas de transmissão. iFood fora (R14) |
| Oferta × autorização | **Ok.** Sem desconto, brinde, frete, urgência ou "primeiro pedido" (R10, R22). Ponto de atenção: a variação B do S1 fala em "sugiro uma combinação com os lanches de hoje". É sugestão de itens existentes a preço de cardápio, não combo com preço (D5). Aceito, com a regra de nunca usar a palavra "combo" antes da D5 |
| Escala × capacidade | **Ok.** O semáforo (verde/amarelo/vermelho) aplica a R6 em tempo real. A tabela única de janelas aprovada no G3 é o plano feito antes. Vermelho recorrente numa janela alimenta essa tabela, e a mídia sai dessa janela (ENT-13 AP-M6, ENT-14 AP-G10) |
| Rastreado × confirmado | **Ok.** Recuperação conta só pedido confirmado (D1). `Ref` lido na mensagem (RASTREADO) e origem declarada (DECLARADO) ficam em colunas separadas (R17) |
| Código único por pedido (G3) | **Ok.** Cópia exata do código, com o exemplo `M-P1` ≠ `P-1`. Nenhum código novo: usa `Q-1`, `Q-2` e `B-{PEÇA}`, todos dentro do padrão |
| Meta (ENT-13) | **Ok.** `M-L1` e `Q-2` dividem a resposta `/oi-balcao`. Pedidos de fora da área com `Ref M` são contados com o bairro (sinal G3, item 2). A planilha v2 tem "% de conversas com `Ref`", que é o teste HR da ENT-13. Taxa de registro ≥ 95% é a mesma da ENT-13 |
| Google (ENT-14) | **Ok.** "Como nos conheceu" v2 separa Google anúncio, Maps/busca e "não sei" (itens 3–5). O pós-entrega vai a todos, sem filtro, como exige a política 7400114. A sugestão da ENT-14 está no verso do `Q-2`, com link só depois do Perfil verificado |
| Festas (G3) | **Ok.** 24/12–01/01 fora da semana base e das leituras D0 + 7 e D0 + 14 |
| Chatbot (R20) | **Ok.** Só app WhatsApp Business: saudação, ausência, respostas rápidas e etiquetas. Nenhuma ferramenta citada ou comparada |
| LGPD e dados pessoais (R18) | **Ok.** O caixa não anota telefone. Registros do dono ficam fora do repositório e o PGI recebe só contagens |

## 3. Conflitos levantados pelo especialista: posição do orquestrador
1. **R12 × contato antigo que volta a escrever por conta própria.**
   - A R12 veta o *disparo* da loja à base antiga, inclusive pedido de consentimento. Um contato antigo que abre a conversa sozinho não foi alvo de disparo.
   - **Recomendação:** aceitar a leitura do especialista. O contato é atendido como qualquer cliente, e a pergunta v2 vai na conversa que ele abriu, igual a todos. O "autorizou" antigo continua sem valor.
   - Cabe ao responsável validar a base legal, porque é questão de LGPD e não de marketing. Se a leitura for mais restritiva, basta tirar esse passo.
2. **Atribuição do `Q-2` por etiqueta.**
   - **Proposta:** a coluna "Q-2 (etiqueta)" recebe o rótulo `ESTIMADO`. É atribuição por regra (primeiro pedido em até 30 dias, janela `HIPÓTESE`). Fica separada do `Q-2` lido na mensagem (`RASTREADO`), e as duas nunca são somadas sem marcação.
   - Isso não afeta o custo por pedido de Meta e Google: o código na mensagem do pedido sempre vence, e `Q-2` não é origem paga.
3. **S4 (pagamento pendente) em janela vermelha.**
   - **Recomendação:** manter a R6 estrita até haver a medição do Art. 9. Reavaliar com 2 semanas de dados.
   - A decisão final é do dono.
4. **Dois códigos no mesmo turno.**
   - A regra "vale o primeiro com código e anota '2 códigos'" é coerente com "um pedido, uma origem paga".
   - Na leitura da VA3, se a contagem de "2 códigos" for relevante, o custo por pedido é recalculado nos dois sentidos para medir a sensibilidade. Aceito.

## 4. Pontos menores (não bloqueiam)
1. **Impressão do `Q-2`.**
   - Recomendo não imprimir antes da D3 (grafia do nome) e da S13.
   - A S13 confirma a grafia e a localização dos bairros; o cartão leva a lista impressa, com "Vila Aymoré" e "Vila Nova Itaim".
   - Linha de horário só depois da S3, como a entrega já diz.
2. **Bases legais pretendidas** (S0–S6 e SB pelo art. 7º, V; S7 pelo art. 7º, IX; S8–S10 pelo art. 7º, I):
   - ficam para o responsável;
   - o legítimo interesse do S7 exige um registro de avaliação de equilíbrio (art. 10), guardado pelo dono.
3. **CHANGELOG.**
   - O nicho já diz "pedir a todos, sem filtrar por satisfação e sem incentivo" (`niches/hamburgueria/followup.md`, linha 13, conferido).
   - Mas o `CHANGELOG.md` não registra essa correção da rodada 0.
   - Não editei o CHANGELOG, porque fica fora da pasta do cliente. Fica a sugestão a Eliasaf para o pull request.
4. **O envio único ao dono cresce.** Somam-se:
   - P11 (já está na lista do Meta);
   - S2, S3, S9, D1, D3;
   - frequência do consentimento, limiares do semáforo, retirada no balcão (igual à P-G1) e custo de impressão do `Q-2`.

   A lista consolidada vai no 99-plano (E6).
5. **Saudação automática.** O gatilho e a ausência agendada não foram verificados em fonte oficial. A entrega não depende deles, porque o `/oi` cobre o caso.
