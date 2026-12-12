---
cliente: entre-irmaos
nome: Entre Irmãos Burguers
nicho: hamburgueria
status: em_onboarding
criado_em: 2026-12-12
atualizado_em: 2026-12-12
responsavel_no_cliente: dono (nome não registrado); contato via Eliasaf
---

# Perfil — Entre Irmãos Burguers (Piloto A)

> Formato de cada campo: `valor` · `ORIGEM` · fonte · data. Campo sem dado: `PENDENTE`.
> Fontes desta versão: site público (conferido de novo em 2026-12-12) e **respostas do dono às 12 perguntas da primeira rodada** (dono, via Eliasaf, 2026-12-12; todas `DECLARADO`). Nenhum dado `CONFIRMADO` por registro comercial.

## Resumo
Hamburgueria artesanal recente na Vila Itaim, Zona Leste de São Paulo (não é o Itaim Bibi). **O balcão é o maior canal.** O delivery é pequeno: uns 30 pedidos pelo WhatsApp, provavelmente por mês (`HIPÓTESE`), e o iFood está no primeiro mês. Entrega em 6 bairros declarados. Já investe R$ 600/mês em mídia (Meta R$ 450, Google R$ 150), com resultados desconhecidos e sem medição de pedido. A capacidade declarada é de até 100 pedidos/hora, a confirmar. Ticket médio desconhecido. Único custo informado: R$ 20 do lanche mais caro (R$ 52,90 no site); comissão do iFood de 30%. **Meta do dono: 5x os pedidos de delivery** (prazo de 3 meses vindo da pergunta), sobre uma linha de base ainda não medida. Quer um chatbot no WhatsApp (fase futura).

## Achados que mudam o plano
1. **O iFood não é o canal dominante:** está no 1º mês, e o balcão é a maior parte. A hipótese H5 da rodada 0 ("dependência do iFood") cai · `DECLARADO` · dono, via Eliasaf · 2026-12-12
2. **Verba rodando sem medição:** R$ 600/mês em Meta e Google, resultados desconhecidos · `DECLARADO` · dono, via Eliasaf · 2026-12-12
3. **Capacidade declarada muito acima da demanda de delivery:** até 100 pedidos/hora contra ~30 pedidos/mês de WhatsApp. Se for confirmada, o limite é demanda, não operação · `DECLARADO` / `HIPÓTESE` · dono, via Eliasaf · 2026-12-12
4. **Comissão de 30% no iFood:** no lanche mais caro, o pedido no iFood deixa cerca de R$ 15,87 a menos que no canal próprio, se o preço for igual (`ESTIMADO`, conta em `BUSINESS.md`)
5. **Localização:** Vila Itaim, Zona Leste (região do Itaim Paulista), não Itaim Bibi. Em Google Ads, "itaim" atrai buscas do Itaim Bibi: exige geografia por raio e negativas · `PÚBLICO` · site · 2026-12-12
6. **Cardápio do site continua só com hambúrgueres:** as abas Combos, Porções, Bebidas e Sobremesas estão vazias. O dono diz que os itens são "os mesmos do site" · `PÚBLICO` · site · 2026-12-12; `DECLARADO` · dono · 2026-12-12
7. **Horário, área e taxa de entrega continuam fora do site,** embora a área agora seja conhecida · `PÚBLICO` · site · 2026-12-12
8. **Consentimento declarado sem prova:** nenhuma mensagem promocional para a base até haver registro · `DECLARADO` · dono, via Eliasaf · 2026-12-12

## Completude (critérios da Skill `client-onboarding`, seção 7)
| Campo crítico | Situação | Origem |
|---|---|---|
| Nome e slug | Preenchido | PÚBLICO |
| Segmento | Preenchido | PÚBLICO / DECLARADO |
| Localização e regiões atendidas | Preenchido (6 bairros) | PÚBLICO / DECLARADO |
| Produtos | Preenchido para hambúrgueres; demais categorias ambíguas | PÚBLICO / DECLARADO |
| Capacidade operacional | Preenchido, com ressalva: falta confirmar entregadores, atendimento, dias e horários | DECLARADO |
| Meta | Preenchida (5x delivery), sem linha de base | DECLARADO |
| Ticket médio | **PENDENTE** (não existe medição) | — |
| Margem de contribuição | **PENDENTE**: só o custo de 1 item e a comissão do iFood; fórmula e faixa em `BUSINESS.md` | DECLARADO / ESTIMADO |
| Processo comercial | **PENDENTE**: só "a atendente responde mais" | DECLARADO |

| Indicador | Valor |
|---|---|
| Completude crítica | 6 de 9 preenchidos (67%), 3 deles com ressalva |
| Confiabilidade (CONFIRMADO ÷ preenchidos) | 0 |
| Lacunas bloqueantes | 5 (abaixo) |

**Status: `em_onboarding`.** Pela Skill, o perfil só passa a `ativo` sem lacunas bloqueantes. Margem e ticket bloqueiam qualquer recomendação de investimento e escala. O diagnóstico (E1) pode seguir com as hipóteses e os dados declarados.

## Lacunas
| Dado | Bloqueante? | Por que importa | Quem fornece | Pergunta |
|---|---|---|---|---|
| Pedidos por mês em cada canal (balcão, iFood, WhatsApp, site) | Sim | Linha de base da meta 5x | Dono | S1 |
| Custos por pedido: CMV dos mais vendidos, embalagem, entrega, taxa de pagamento, taxa de entrega cobrada | Sim | Margem por pedido → custo por pedido máximo | Dono | S2 |
| Ticket médio por canal | Sim | Margem e custo por pedido máximo | Registro de pedidos (medir) | S1 + registro |
| Dias e horários; entregadores e atendentes no pico; o que os 100/h incluem | Sim | Capacidade real; horários de anúncio e mensagens | Dono | S3 |
| Resultados e configuração da mídia atual (R$ 600/mês) | Sim (para qualquer decisão de mídia) | Saber se a verba atual gera pedido | Dono (exportações) | S5 |
| Itens além dos hambúrgueres | Não | Ticket e cardápio | Dono | S4 |
| Quem administra contas, site e Perfil | Não | Execução e exportações | Dono | S6 |
| Prova de consentimento da base | Não (bloqueia só a recompra) | LGPD | Dono | S7 |
| Meta inclui iFood? Prazo | Não | Canal prioritário | Dono | S8 |

Perguntas organizadas em `OPEN-QUESTIONS.md` (enviar primeiro S1–S3).

## Desejos para fase futura
- Chatbot no WhatsApp (resposta 10). Sem ferramenta nem integração nesta fase.

## Arquivos
`BUSINESS.md` · `MARKETING.md` · `SALES.md` · `TRACKING.md` · `GOALS.md` · `OPEN-QUESTIONS.md` · `SOURCES.md` · `history/`
