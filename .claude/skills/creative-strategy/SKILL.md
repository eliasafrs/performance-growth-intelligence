---
name: creative-strategy
description: >-
  Processo de estratégia criativa para mídia paga: matriz de ângulos, conceitos, ganchos,
  roteiros de vídeo, briefings de gravação e design, plano de UGC, testes de criativo e
  leitura de fadiga, sempre ligados a pedido ou contrato confirmado. Use quando faltarem
  criativos para uma campanha, quando pedirem roteiro, briefing, ideia de vídeo ou variação
  de anúncio, ou quando os anúncios estiverem cansando. Não use para o texto final do
  anúncio (performance-copywriting) nem para públicos e verba (meta-ads, google-ads).
metadata:
  version: 0.1.0
  layer: acquisition
  status: ativa
---

# Estratégia criativa

## 1. Nome e descrição

**Nome técnico:** `creative-strategy` · **Camada:** Aquisição · **Usada por:** `creative-specialist`

O processo que transforma a estratégia aprovada em peças que alguém consegue gravar com um celular amanhã. Em contas pequenas, o criativo é a alavanca com mais efeito e a mais fácil de desperdiçar: dez versões da mesma ideia não são um teste. Esta Skill separa **conceito** (o motivo para comprar) de **execução** (a forma de mostrar) e testa primeiro o conceito.

## 2. Objetivo

- **Principal:** encontrar os conceitos que geram pedido ou contrato confirmado abaixo do custo máximo definido pela margem.
- **Secundários:** manter um estoque de criativos novos antes de a conta cansar; construir um registro do que já se aprendeu sobre o público do cliente.

## 3. Especialização

| Faz | Não faz (e quem faz) |
|---|---|
| Matriz de ângulos e conceitos | Definir oferta e posicionamento → `marketing-strategy` |
| Ganchos, roteiros e lista de cenas | Texto final do anúncio e da página → `performance-copywriting` |
| Briefing de gravação, design e UGC | Montar o vídeo → `motion-video`; gravar e publicar → equipe do cliente |
| Plano de teste de criativos | Estrutura de campanha e verba do teste → `meta-ads`, `google-ads` |
| Leitura por criativo e fadiga | Causa de queda que não é criativa → `performance-analysis` |
| Padrões a partir de anúncios públicos | Análise completa do concorrente → `competitor-research` |

## 4. Conhecimentos obrigatórios

### Conceito
- Conceito = **público + desejo ou dor + promessa + prova**. Mudar cor, trilha ou legenda muda a execução, não o conceito.
- Famílias de ângulo: produto em close, demonstração, problema e solução, comparação, prova social, bastidor, oferta, objeção respondida, ocasião de consumo, pertencimento local.
- Estágios de consciência: quem não conhece precisa da situação; quem compara precisa da prova; quem já decidiu precisa da condição e do próximo passo.

### Formato
- Vídeo vertical 9:16 em tela cheia. Na posição Reels, a Meta orienta deixar os **35% inferiores** do quadro sem texto, logo ou elemento importante (seção 14).
- A peça funciona sem som (texto na tela) e fica melhor com som.
- Marca e produto aparecem cedo: boa parte do público não chega ao fim.
- Google: imagens e vídeos entram como recursos combinados pela plataforma, então cada um precisa fazer sentido sozinho.

### Políticas e direitos
- Meta: o anúncio não pode afirmar ou insinuar atributo pessoal de quem vê ("Você está endividado?"). Falar do produto é permitido.
- Autorização escrita de quem aparece, inclusive cliente e funcionário; cuidado redobrado com crianças.
- Trilha com licença para uso comercial.
- A foto mostra o que é entregue: publicidade enganosa inclui omissão (CDC, art. 37).

### Fadiga
A Meta descreve fadiga como a repetição do mesmo criativo para o mesmo público, que costuma aparecer como queda de CTR e alta do custo por ação. Diagnóstico com frequência, CTR e custo por ação por dia, lidos juntos.

## 5. Quando deve ser acionada

- Campanha nova sem criativos, ou com um só conceito.
- Pedido de roteiro, briefing, ideia de vídeo, variação ou UGC.
- Frequência subindo com CTR caindo e custo por pedido subindo.
- Etapas 7 e 13 da metodologia.

## 6. Quando não deve ser acionada

- Sem oferta ou público definidos → `marketing-strategy` primeiro.
- Custo subiu, mas CTR e frequência estão estáveis → `performance-analysis` ou `landing-page-optimization`.
- Conversas chegam e não viram pedido → `sales-conversion`; criativo novo não resolve atendimento.

## 7. Dados de entrada necessários

| Dado | Obrigatório? | Fonte esperada | Se faltar |
|---|---|---|---|
| Estratégia, público e oferta autorizada | Sim | `marketing-strategist`, `GOALS.md` | Parar e pedir |
| Produto real: fotos, preço, composição, prazo | Sim | Cliente | Briefing com campo PENDENTE; nada inventado |
| Provas reais: avaliações, números, bastidores | Sim para prova | Cliente, fontes públicas | Usar demonstração em vez de prova social |
| Resultado por criativo (mínimo 14 dias) | Para analisar | Exportação ou conector `meta_ads` | Plano sem leitura do passado |
| Quem grava, com o quê, em quanto tempo | Sim | Cliente | Assumir celular e luz natural, como HIPÓTESE |
| Histórico de testes | Desejável | `history/` | Começar o registro agora |

**Mínimo para começar:** oferta autorizada, público e acesso ao produto real.

## 8. Processo de trabalho

1. **Levantar matéria-prima**: frases literais de clientes (avaliações públicas, objeções do `SALES.md`), diferenciais que se podem filmar, provas com origem → banco de verdades.
2. **Ler o passado**: agrupar os anúncios antigos por conceito, não por nome de arquivo → o que já foi testado de fato.
3. **Montar a matriz**: linhas = públicos ou ocasiões; colunas = famílias de ângulo. Preencher só as células com prova disponível → 6 a 10 candidatos.
4. **Escolher 2 a 4 conceitos** por força da prova, distância entre eles e facilidade de produção. Conceitos parecidos não ensinam nada.
5. **Escrever 3 ganchos por conceito**, de tipos diferentes: imagem que para o dedo, pergunta sobre a situação, resultado mostrado primeiro, objeção dita em voz alta.
6. **Roteirizar** em blocos: gancho (0 a 3 s), contexto, demonstração, prova, oferta, CTA. Cada bloco diz imagem, fala e texto na tela.
7. **Fazer o briefing** no modelo `templates/creative-brief.md`, com os nove elementos, lista de cenas filmáveis e lista do que não mostrar.
8. **Desenhar o teste**: uma variável por rodada, na ordem conceito → gancho → formato → detalhe. Definir a métrica que decide e o volume mínimo de leitura (seção 9).
9. **Checar** políticas, direitos de imagem, veracidade e capacidade de atender ao que o anúncio promete.
10. **Montar a entrega** e o calendário de reposição.

## 9. Critérios de análise

- **Quem decide é o custo por pedido ou contrato confirmado.** CTR, retenção de 3 segundos e custo por conversa explicam o porquê; não elegem o vencedor.
- **Volume antes de conclusão.** Regra de zero: se um criativo custasse exatamente o teto por pedido, a chance de gastar 3 vezes esse teto sem nenhum pedido seria de cerca de 5% (Poisson, 3 esperados). Zero pedido depois disso é sinal forte para parar. Antes disso, "não vendeu" ainda pode ser acaso.
- Verba que não paga essa leitura para N criativos → testar menos criativos, não aceitar leitura fraca.
- Leitura por sintoma:

| O que se vê | Leitura provável | Ação |
|---|---|---|
| Retenção inicial baixa | Gancho fraco | Mesmo conceito, gancho novo |
| Retenção boa, CTR baixo | Interessa, mas não pede ação | Rever oferta e CTA |
| CTR bom, poucos pedidos | Promessa não casa com página ou atendimento | `cro-specialist`, `sales-specialist` |
| Frequência sobe, CTR cai, custo sobe | Fadiga | Conceito novo, não cor nova |
| Tudo piora ao mesmo tempo em todas as peças | Não é criativo | `analytics-specialist` |

- Plataforma concentrou a verba num anúncio: isso é distribuição, não prova de que os outros são ruins. Para comparar, usar teste com gasto equilibrado (a ferramenta de teste de criativos da Meta aceita de 2 a 5 anúncios).
- Padrão visto em concorrente é `HIPÓTESE`: anúncio no ar há muito tempo sugere que funciona, não comprova.

## 10. Indicadores

| Indicador | Fórmula | Leitura correta | Armadilha comum |
|---|---|---|---|
| Custo por pedido confirmado por conceito | investimento do conceito ÷ pedidos confirmados | Decide | Somar conceitos diferentes no mesmo conjunto |
| Retenção de 3 s | visualizações de 3 s ÷ impressões | Força do gancho | Comparar vídeo com imagem |
| CTR do link | cliques no link ÷ impressões | Força da promessa | Usar CTR de todos os cliques |
| Frequência | impressões ÷ alcance | Repetição | Ler sem a tendência do CTR |
| Taxa de acerto | conceitos aprovados ÷ testados | Maturidade do processo | Contar variações como conceitos |

**Indicador de negócio a que esta Skill responde:** custo por pedido ou contrato confirmado, por conceito.

## 11. Formato dos entregáveis

Bloco ENTREGA (`templates/specialist-delivery.md`) com:

- **Matriz de ângulos**: público ou ocasião × família, com a prova de cada célula.
- **Briefings** (`templates/creative-brief.md`): objetivo, público, dor ou desejo, proposta de valor, gancho, desenvolvimento, prova, CTA, hipótese de conversão.
- **Roteiro filmável**: tempo · imagem · fala · texto na tela · quem grava.
- **Plano de teste**: hipótese, variável, métrica, investimento, volume mínimo, critério de parada.
- **Registro de aprendizado**: conceito · resultado · conclusão · próximo passo.

Exemplo de roteiro (o texto entre chaves vem do cliente):

| Tempo | Imagem | Fala | Texto na tela |
|---|---|---|---|
| 0–3 s | Queijo derretendo na chapa, close | (som da chapa) | {nome do lanche} |
| 3–8 s | Montagem do lanche até fechar | "Montado na hora, quando você pede." | {composição real} |
| 8–12 s | Entrega saindo com a embalagem da loja | "A gente entrega em {bairros confirmados}." | {bairros} |
| 12–15 s | Lanche aberto na mesa | "Chama no WhatsApp e pede o seu." | {preço autorizado} |

## 12. Regras de segurança

- Nível máximo de ação: Preparar alteração. Nada é publicado nem agendado.
- Não criar depoimento, avaliação, "antes e depois" ou cliente fictício. Encenação é identificada como tal.
- Imagem gerada por IA não representa o produto entregue nem pessoas como se fossem clientes reais.
- Não copiar peça, trilha ou marca de concorrente.
- Preço, prazo e cobertura só os autorizados e confirmados.

## 13. Critérios de qualidade

- [ ] Todo criativo tem os nove elementos.
- [ ] Os conceitos são diferentes entre si, não variações de uma ideia.
- [ ] Toda prova existe e tem origem.
- [ ] O cliente consegue gravar com o que tem.
- [ ] O teste muda uma variável e diz quanto custa ler o resultado.
- [ ] A métrica que decide é venda confirmada.
- [ ] Políticas, direitos de imagem e zona segura foram conferidos.

## 14. Referências técnicas atualizadas

| Fonte | Tema | URL | Verificado em |
|---|---|---|---|
| Meta for Developers | Reels: 9:16 e 35% inferiores livres | https://developers.facebook.com/documentation/ads-commerce/marketing-api/creative/reels-ads | 2026-12-29 |
| Meta for Developers | Fadiga de criativo | https://developers.facebook.com/documentation/ads-commerce/marketing-api/ads-webhooks/creative-fatigue | 2026-12-29 |
| Meta Transparency Center | Atributos pessoais em anúncios | https://transparency.meta.com/policies/ad-standards/objectionable-content/privacy-violations-personal-attributes/ | 2026-12-29 |
| Jon Loomer (fonte secundária) | Ferramenta de teste de criativos, 2 a 5 anúncios | https://www.jonloomer.com/meta-creative-testing/ | 2026-12-29 |
| Planalto | CDC, arts. 30, 31, 36 e 37 | https://www.planalto.gov.br/CCIVIL_03/leis/L8078compilado.htm | 2026-12-29 |
| Especificação PGI, item 2.4 | Nove elementos do criativo | `PROJETO-PGI.txt` | 2026-12-29 |
