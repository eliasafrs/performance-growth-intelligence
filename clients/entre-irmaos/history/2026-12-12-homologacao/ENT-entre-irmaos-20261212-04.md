---
tipo: ENTREGA
id: ENT-entre-irmaos-20261212-04
responde_a: PED-entre-irmaos-20261212-04
depende_de: [ENT-entre-irmaos-20261212-01, ENT-entre-irmaos-20261212-02]
cliente: entre-irmaos
especialista: google-ads-specialist (Skill google-ads)
status: parcial
confianca: baixa
nivel_de_acao: preparar_alteracao   # só como documento; nada executado em conta ou no Business Profile
requer_aprovacao: sim
---

<!-- Registrada pelo growth-orchestrator em 2026-12-12 a partir da resposta do google-ads-specialist (o especialista não escreve arquivos). Validação do orquestrador ao final. -->

## Resumo executivo
O plano tem duas fases. **Fase A, sem verba:** completar o Business Profile, que hoje não está verificado. Nas buscas na web de 2026-12-12 não encontrei nenhuma página da loja, o que não prova que o perfil não existe. **Fase B, pesquisa paga:** uma campanha de Pesquisa local com intenção de "pedir agora". Ela usa correspondência de frase e exata, geografia por raio ou bairros a partir da Rua Cachoeira Mangaval, 454, a opção de local **"Presença"** e negativas para o Itaim Bibi e para buscas sem intenção de compra. O lance começa em CPC manual.

A Fase B só começa depois de R9 (perfil completo) e dos portões V1 a V6. Ela também depende de um caminho que transforme o clique em **pedido confirmado registrado**: o GCLID (identificador do clique) segue do site até o WhatsApp e volta pela importação de conversões off-line. Clique, ligação, rota e conversa nunca contam como pedido.

Por enquanto não recomendo campanha de marca: não há evidência pública de terceiros nessa busca. Performance Max fica fora. O impacto esperado é ter pedidos do canal próprio vindos de quem já procura no Google, com custo por pedido ≤ CPP_max_próprio. O tamanho desse impacto é `HIPÓTESE` até chegarem P4 a P6 e a linha de base V1.

## 1. Contexto
- **Pergunta (PED-04):** que plano de Google, com o Business Profile primeiro e a pesquisa local depois, capta quem quer pedir agora na região sem gastar com buscas do Itaim Bibi ou sem intenção de compra.
- **Objetivo de negócio:** pedidos confirmados pelo caixa no canal próprio (site + WhatsApp) e margem por pedido · `HIPÓTESE` até a P12 · ENT-02.
- **Restrições aplicadas:** R1 a R3, R5 a R10, R16, R17 e R19 (Briefing E4), com R9 como prioridade obrigatória. Portões V1 a V6 e fórmulas do Artefato 6 da ENT-02.
- **Situação:** rodada 0, sem nenhum dado do dono. Área (P6), horários e capacidade (P5), margem (P4), conta Google Ads e acessos (P8, P9) e mensuração estão todos `PENDENTE`.

## 2. Diagnóstico
Nível de evidência: **hipótese**. Os fatos são `PÚBLICO`; nada foi medido.

- **Problema 1. A presença local é desconhecida.** O site leva ao endereço no Maps, mas o dono, a verificação, a nota e as avaliações do perfil não foram vistos (`MARKETING.md`). Duas buscas na web pelo nome da loja não trouxeram nenhuma página dela, nem própria nem de terceiros · `PÚBLICO` · WebSearch · 2026-12-12. Isso é inconclusivo, porque não consigo consultar o Google Maps com as ferramentas desta fase.
- **Problema 2. O nome do bairro é ambíguo.** Uma busca com "Itaim" + hamburgueria trouxe só casas e notícias do Itaim Bibi: Guia da Semana ("hamburgueria ... novidade no Itaim"; "All In Burger inaugura filial no bairro Itaim Bibi") e BaresSP (hamburguerias do Itaim) · `PÚBLICO` · WebSearch · 2026-12-12. Portanto "itaim" sozinho é um termo contaminado: não pode ser palavra-chave nem critério de geografia.
- **Problema 3. A conversão não é mensurável hoje.** O pedido fecha no WhatsApp e a mensuração é "não confiável" (`TRACKING.md`). Sem trazer o pedido confirmado de volta ao Google Ads, nenhum lance automático e nenhum custo por pedido são possíveis.
- **Problema 4. O nome também é ambíguo.** "Entre Irmãos" é uma expressão comum, e o nome tem duas grafias em uso (D3). Buscas de marca podem misturar outros negócios e frases sobre irmãos · `HIPÓTESE`, a validar no relatório de termos de pesquisa.
- **Oportunidade:** quem procura "hamburgueria perto de mim" ou "hambúrguer delivery" dentro da área já quer comer agora. O Business Profile capta parte disso sem verba, e a pesquisa paga completa com controle total de geografia, horário e termos.

## 3. Dados utilizados
| Dado | Valor | Origem | Fonte | Período |
|---|---|---|---|---|
| Endereço | Rua Cachoeira Mangaval, 454, Vila Itaim, Zona Leste (Itaim Paulista; CEP a confirmar) | PÚBLICO | site; ruacep.com.br (ENT-02) | 2026-12-12 |
| Cardápio | 10 hambúrgueres, de R$ 25,90 a R$ 52,90, pão brioche, burger de 120 g na maioria | PÚBLICO | site (`BUSINESS.md`) | 2026-12-12 |
| Horário, área e taxa | Não publicados | PÚBLICO | site | 2026-12-12 |
| Business Profile | Não localizado nas buscas web; Maps não consultado | PÚBLICO (inconclusivo) | WebSearch | 2026-12-12 |
| Itaim Bibi domina buscas com "Itaim" + hamburgueria | 3 de 3 resultados relevantes eram do Itaim Bibi | PÚBLICO | guiadasemana.com.br; baressp.com.br | 2026-12-12 |
| Opções de local | Segmentação: "Presença ou interesse" (padrão e recomendada pelo Google) ou "Presença" (quem está ou costuma estar na área). Exclusão: só "Presença" | PÚBLICO | Ajuda Google Ads 1722038 | consulta 2026-12-12 |
| Raio | Mínimo de 1 km; raios pequenos podem exibir de forma intermitente; CEP e região dependem do país | PÚBLICO | Ajuda Google Ads 1722043 | consulta 2026-12-12 |
| Tipos de correspondência | Ampla (padrão, recomendada com Lances Inteligentes), frase e exata. As negativas se comportam de forma diferente das positivas | PÚBLICO | Ajuda Google Ads 7478529 | consulta 2026-12-12 |
| Lances | CPC manual (controle por grupo e palavra-chave); Maximizar cliques (campanhas novas sem dados de conversão; aceita limite de CPC máximo); Maximizar conversões; CPA desejado. A página não define um volume mínimo de conversões | PÚBLICO | Ajuda Google Ads 2472725 (pt-BR e en) | consulta 2026-12-12 |
| CPC otimizado | Indisponível em Pesquisa desde a semana de 31/03/2025, segundo a versão em inglês. A versão em português ainda o descreve. Divergência registrada: não usar | PÚBLICO | Ajuda Google Ads 2472725 | consulta 2026-12-12 |
| Conversões off-line | Exigem codificação automática; o GCLID é salvo com o registro; Central de dados e Planilhas importam até 90 dias atrás; respeitar o consentimento de cookies | PÚBLICO | Ajuda Google Ads 7012522 | consulta 2026-12-12 |
| Mudanças de 2026 | Abr/2026: conversões otimizadas para web e para leads viraram uma configuração só. 15/06/2026: uploads off-line migram para a API Data Manager | PÚBLICO | Ajuda Google Ads 2998031 | consulta 2026-12-12 |
| Recurso de mensagem (WhatsApp) | Funciona em Pesquisa e Performance Max; exige verificação do anunciante e WhatsApp Business ativo; o título não pode citar a plataforma; novos anunciantes podem ter impressões limitadas. A página não diz como mede conversão | PÚBLICO | Ajuda Google Ads 14888522 | consulta 2026-12-12 |
| Recurso de local | Vincular o Perfil da Empresa não é obrigatório, mas é o recomendado para loja própria. Locais marcados como fechados não aparecem | PÚBLICO | Ajuda Google Ads 2404182 | consulta 2026-12-12 |
| Programação de anúncios | Até 6 programações por dia por campanha | PÚBLICO | Ajuda Google Ads 6372656 (es-419) | consulta 2026-12-12 |
| Marcas de terceiros | Sem restrição como palavra-chave; restrita no texto do anúncio de concorrente direto | PÚBLICO | Política Google Ads 6118 | consulta 2026-12-12 |
| Área de cobertura do Perfil | Só para empresa de serviço local ou híbrida; até 20 áreas; no máximo 2 h de carro; **sem raio** (cidade, CEP ou região); edições aprovadas aparecem em até 48 h | PÚBLICO | Ajuda Perfil da Empresa 9157481 | consulta 2026-12-12 |
| Links de pedido e cardápio | 1 link de cardápio; links de pedido por tipo de transação (a página em português diz 10 por categoria; outra página cita 20). Link preferido pela empresa. Link de pedido exige empresa verificada e precisa permitir concluir o pedido | PÚBLICO | Ajuda Perfil 6218037 e 13769188 | consulta 2026-12-12 |
| Avaliações | Proibido oferecer incentivo, pedir avaliação de forma seletiva, desencorajar avaliações negativas, publicar conteúdo com conflito de interesses ou avaliações falsas | PÚBLICO | Política de contribuição 7400114 | consulta 2026-12-12 |
| Margem, ticket, capacidade, área, horário, conta Ads, conversão | PENDENTE | — | `PROFILE.md`, `OPEN-QUESTIONS.md` | — |

## 4. Recomendações
| # | Recomendação | Plano de execução | Recursos | Nível de ação | Requer aprovação? |
|---|---|---|---|---|---|
| 1 | **Fase A: Business Profile completo (R9)** | Artefato 1: auditar, reivindicar ou verificar e preencher | Dono (P9); orquestrador para o texto | preparar_alteracao | sim |
| 2 | **Decidir o tipo de empresa no Perfil** (híbrida ou serviço local) | Depende de haver retirada ou atendimento no endereço (nova pergunta P-G1) | Dono | recomendar | sim |
| 3 | **Caminho de conversão: pedido confirmado → Google Ads** | Artefato 7. Especificação para o tracking (Fase 2) | Quem administra o site; equipe do caixa | preparar_alteracao | sim |
| 4 | **Fase B: campanha de Pesquisa local "pedir agora"** | Artefatos 2 a 6 e 8; briefing no Artefato 10 | Conta Google Ads em nome do dono (P8, P9) | preparar_alteracao | sim |
| 5 | **Geografia por raio ou bairros a partir do endereço, opção "Presença"** | Artefato 5 | P6 | preparar_alteracao | sim |
| 6 | **Negativas desde o primeiro dia** (Itaim Bibi, homônimos do nome, buscas sem intenção de compra) e revisão semanal dos termos de pesquisa | Artefato 4 | Quem operar a conta | preparar_alteracao | sim |
| 7 | **Lance inicial em CPC manual, com teto por fórmula.** Migrar para Maximizar conversões ou CPA desejado só com o pedido confirmado sendo importado | Artefato 7 | — | recomendar | sim |
| 8 | **Campanha de marca: não agora.** Fazer a verificação manual descrita no Artefato 11 | Artefato 11 | Dono (3 buscas pelo celular) | recomendar | não |
| 9 | **Performance Max fora** | Artefato 12 | — | recomendar | não |

## 5. Justificativas
| # | Por que | Dados que sustentam | Alternativa descartada e motivo |
|---|---|---|---|
| 1 | O Maps capta a intenção local sem custo, e o recurso de local dos anúncios funciona melhor com o perfil vinculado | Nicho `acquisition.md`; Ajuda 2404182 | Começar pela pesquisa paga: paga pelo que pode ser grátis e viola R9 |
| 2 | Área de cobertura só vale para empresa de serviço local ou híbrida, e esconder o endereço muda a forma como a loja aparece | Ajuda 9157481 | Escolher sem saber se há retirada: risco de perfil incorreto |
| 3 | Sem o pedido confirmado voltando ao Google, o algoritmo otimiza clique ou conversa (viola R1 e R16) | `TRACKING.md`; Ajuda 7012522 e 2998031 | Usar "clique no WhatsApp" como conversão principal: mede intenção, não venda |
| 4 | A demanda de "pedir agora" já existe e é local. Frase e exata dão controle sem conversão confiável | Ajuda 7478529 (ampla é recomendada com Lances Inteligentes, que dependem de conversão) | Ampla com IA Max: expande para termos e lugares fora do controle; com IA Max, o lugar citado na busca tem prioridade (Ajuda 1722043) |
| 5 | Entrega física exige que o comprador esteja na área. "Presença ou interesse" inclui quem só demonstra interesse pela região | Ajuda 1722038 | Manter o padrão "Presença ou interesse": paga clique de quem não pode receber o pedido |
| 6 | "Itaim" atrai o Itaim Bibi; "entre irmãos" é expressão comum | WebSearch 2026-12-12 | Negativar "itaim" sozinho: bloquearia "vila itaim" e "itaim paulista" |
| 7 | Lance automático por conversão sem conversão confiável otimiza ruído | Ajuda 2472725 (Maximizar cliques serve a campanhas sem dados de conversão; CPC otimizado descontinuado em Pesquisa) | Maximizar conversões desde o início: sem sinal confiável. Maximizar cliques: aceitável como segunda opção com limite de CPC, mas tira o controle por palavra-chave |
| 8 | Marca só vale a pena se houver terceiros na busca ou desvio para intermediário com comissão | Skill §9; busca pública sem terceiros | Campanha de marca por precaução: paga cliques que viriam de graça |
| 9 | Performance Max exige conversão confiável e custo por pedido provado na pesquisa | Skill §9; ENT-02 (Artefato 4) | — |

## 6. Hipóteses
| Hipótese | Como testar | Métrica | Duração | Critério de sucesso |
|---|---|---|---|---|
| HG1. O perfil completo gera pedidos com origem Google/Maps (= H4 da ENT-02) | Origem declarada antes e depois de completar o perfil; site no perfil com UTM própria | Pedidos confirmados com origem Google/Maps (DECLARADO); ações do perfil (apoio) | 4 semanas · HIPÓTESE | Aumento sobre a linha de base V1 |
| HG2. A pesquisa local "pedir agora" gera pedido confirmado com custo ≤ CPP_max_próprio | Teste T1 (Artefato 9) | Custo por pedido confirmado (RASTREADO via importação + DECLARADO para conferir) | Até atingir N_teste ou a regra de parada · HIPÓTESE | CPP_observado ≤ CPP_max_próprio, com pedidos dentro de C_ociosa |
| HG3. A ida pelo site (carrinho → WhatsApp com código) converte mais por custo do que o recurso de mensagem direto | Teste T2, depois de T1 | Custo por pedido confirmado por caminho | Depois de T1 · HIPÓTESE | Menor custo por pedido confirmado vence |
| HG4. Termos com bairro ("hamburgueria vila itaim") convertem mais que os genéricos | Grupos separados no T1 | Custo por pedido confirmado por grupo | Dentro do T1 | Diferença consistente entre grupos |
| HG5. Não há terceiros na busca da marca | Artefato 11 | Presença de anúncios de terceiros ou do iFood acima do site | 1 semana de verificação | Ausência = sem campanha de marca |

## 7. Riscos
| Risco | Probabilidade | Impacto | Mitigação |
|---|---|---|---|
| Cliques do Itaim Bibi ou de outras regiões | alta se usarem "itaim" ou o padrão de local | médio | "Presença", raio ou bairros a partir do endereço, bloco de negativas I, revisão semanal dos termos |
| Otimizar clique ou conversa em vez de pedido | alta sem tracking | alto | CPC manual; nenhuma conversão de apoio como "principal"; decisão só por pedido confirmado (R1, R16) |
| GCLID perdido entre o site e o WhatsApp | alta | alto | Código do pedido no texto pré-preenchido; origem declarada como conferência (R17) |
| LGPD: guardar o GCLID sem consentimento de cookies | média | alto | Banner de consentimento antes de capturar; os dados ficam em `data/imports/` (R18); nada de telefone com hash sem base legal registrada |
| Perfil com informação falsa (área ou horário não confirmados) | média | alto | Publicar só depois de P5 e P6; nunca anunciar área não confirmada |
| Avaliações pedidas de forma seletiva ou com incentivo | média | alto (remoção e penalidade) | Pedir a todos os clientes reais, sem incentivo (política 7400114); fluxo da E5 |
| Raio pequeno com exibição intermitente | média | baixo | Preferir bairros se a interface aceitar; senão, raio que cubra a área (mínimo de 1 km) |
| Demanda acima da capacidade | desconhecida | alto | Programação só em janelas com C_ociosa (R6) |
| Conta criada no nome de terceiros | média | alto | A conta é do dono; a agência só tem acesso (P9) |
| Mudança na API de importação (Data Manager) | certa (já anunciada) | médio | O desenho da importação na Fase 2 já parte da Data Manager ou da Central de dados |

## 8. Indicadores
| Indicador | Tipo | Linha de base e origem | Meta | Prazo |
|---|---|---|---|---|
| Custo por pedido confirmado (Google) = investimento ÷ pedidos confirmados atribuídos, separando rastreado e declarado | negócio | sem dado | ≤ CPP_max_próprio = M_próprio × f | durante o T1 |
| Margem gerada pela campanha = Σ pedidos confirmados × M_próprio − investimento | negócio | sem dado (P4) | > 0 | fim do T1 |
| Pedidos confirmados com origem Google/Maps | apoio | sem dado (DECLARADO, V1) | acima da base | 4 semanas depois do perfil |
| % do gasto em termos sem intenção ou fora da área = custo desses termos ÷ custo total | apoio (desperdício) | — | tendendo a 0, revisão semanal | contínuo |
| Taxa clique → pedido confirmado (TC) | apoio (alimenta o lance) | sem dado | medir | T1 |
| Avaliações no Perfil (contagem e nota) | apoio | não verificado | crescer só com clientes reais | contínuo |
| Ações do perfil (ligações, rotas, cliques no site) | apoio, nunca pedido | não verificado | — | contínuo |

## 9. Próxima ação
- **O quê:** (1) o orquestrador inclui no envio ao dono a pergunta P-G1 (há retirada ou atendimento no endereço?) e as decisões D-G2 a D-G4 (Aprovações) junto com as P1 a P12. (2) O dono localiza a loja no Google Maps pelo celular e diz se o perfil existe, quem é o dono e se está verificado (P9). (3) O dono faz a verificação de marca do Artefato 11. · **Quem:** orquestrador e dono · **Depende de:** aceite desta ENT (portão G3) · **Quando:** nesta rodada. A Fase B só começa depois de R9 e de V1 a V6.

## Lacunas
| Dado que falta | Impacto na recomendação | Quem pode fornecer |
|---|---|---|
| Situação do Perfil (existe, dono, verificado, nota, avaliações, duplicatas) | Define o ponto de partida da Fase A | Dono (P9); leitura pelo Maps |
| P-G1: retirada ou atendimento no endereço? | Tipo de empresa e área de cobertura no Perfil | Dono |
| P6: bairros e taxas | **Bloqueia** a geografia do Perfil e dos anúncios e as negativas de regiões vizinhas | Dono |
| P5: horários e capacidade por janela | **Bloqueia** a programação e as horas do Perfil | Dono |
| P4 e D2: M_próprio e f | **Bloqueia** o CPP_max e o teto de lance | Dono |
| P8 e P9: conta Google Ads (existe? de quem?) e histórico | Auditoria; fuso e configurações da conta | Dono |
| P7: itens e preços | Palavras-chave de produto e combo; texto dos anúncios | Dono |
| D3: grafia do nome | Palavras-chave de marca, nome no Perfil, anúncios | Dono |
| Aceita pedido por telefone (ligação)? | Recurso de chamada sim ou não | Dono (P10) |
| O link do carrinho do site (que termina no WhatsApp) é aceito como "link de pedido" no Perfil? | Botão de pedido próprio no Perfil | Verificar na interface ao editar |
| Lista de categorias do Perfil e editor de cardápio para a conta | Nomes exatos das categorias | Verificar na interface |
| Volume de busca e estimativas de lance | Priorização dos grupos (não estimei) | Planejador de palavras-chave com a conta do dono |

## Dependências e conflitos
- **Tracking, sem especialista ativo (Fase 2):** o Artefato 7 é a especificação de o que medir. A implementação (captura do GCLID, código no WhatsApp, importação) fica com o tracking. Sem ela, V6 não fecha e a Fase B não começa.
- **Copy, sem especialista ativo (Fase 2):** os anúncios e a descrição do Perfil são referências, `parcial`.
- **E5 (follow-up):** a pergunta "como nos conheceu" precisa separar "Google: anúncio" de "Google: Maps/busca". O cliente raramente sabe distinguir, por isso o código no texto pré-preenchido é a fonte principal e a origem declarada só confere. O pedido de avaliação (E5) segue a política 7400114.
- **E3 (Meta):** mesma área e mesmos horários. Pedidos com dois toques precisam de uma regra de atribuição combinada no tracking. Até lá, reportar rastreado e declarado separados (R17).
- **Financeiro (Fase 3):** M_próprio, f e CPP_max saem só como fórmula.
- **Possível conflito com o iFood:** o Perfil pode mostrar o iFood como link de terceiros. Marcar o site como "Preferido pela empresa" não tira o iFood. Nunca ocultar ou desestimular o iFood (R4 da ENT-02). Ocultar links de terceiros é decisão do dono (D-G3).

## Aprovações necessárias
- [ ] Reivindicar, verificar e editar o Business Profile conforme o Artefato 1 (o dono executa).
- [ ] P-G1 e decisão do tipo de empresa: híbrida ou serviço local.
- [ ] D-G2. Texto da descrição do Perfil e link de cardápio/pedido para o site.
- [ ] D-G3. Link preferido no Perfil (site próprio) e se os links de terceiros (iFood) ficam visíveis. O PGI recomenda mantê-los visíveis.
- [ ] Mudança no site para levar o GCLID e o código do pedido ao WhatsApp, com banner de consentimento (Fase 2).
- [ ] Registro do código do pedido no caixa (equipe).
- [ ] Criar a conta Google Ads em nome do dono, se não existir (P8, P9).
- [ ] Campanha de Pesquisa do Artefato 10, depois de R9 e de V1 a V6, com a verba máxima de teste por escrito (V6).
- [ ] D-G4. Regra de parada (k) do teste T1.

---

## Artefatos

### Artefato 1. Checklist do Business Profile (Fase A, sem verba)
| # | Item | Situação | Ação | Responsável | Depende de |
|---|---|---|---|---|---|
| 1 | Existência e propriedade | Não verificado (buscas na web não acharam a loja; Maps não consultado) | Buscar "Entre Irmãos" + Vila Itaim no Maps pelo celular; se existir, reivindicar; se não existir, criar | Dono | P9 |
| 2 | Verificação | Desconhecida | Concluir a verificação. Sem ela, não há link de pedido nem edições publicadas | Dono | 1 |
| 3 | Duplicatas | Desconhecida (duas grafias e dois @ aumentam o risco) | Procurar perfis duplicados e pedir a remoção ou junção pelo suporte | Dono | 1 |
| 4 | Nome | Grafia indefinida | Nome igual ao do mundo real (D3), sem palavras extras como "delivery" ou "Itaim". Conferir as diretrizes de representação antes de editar | Dono | D3 |
| 5 | Tipo de empresa | Desconhecido | Atende ou entrega retirada no endereço → **híbrida** (endereço visível + área). Só entrega → **serviço local** (o Google manda remover o endereço e manter a área) | Dono | P-G1 |
| 6 | Endereço e pino | Rua Cachoeira Mangaval, 454, Vila Itaim · PÚBLICO | Confirmar o CEP; pino na porta certa | Dono | — |
| 7 | Área de cobertura | Não publicada | Bairros ou CEPs da P6, **até 20 áreas**, no máximo **2 h** de carro, **sem raio** (Ajuda 9157481). Nunca incluir área não confirmada | Dono | P6 |
| 8 | Categoria principal | Desconhecida | "Hamburgueria" (conferir o nome exato na lista do Perfil). Secundárias só se forem verdade | Dono | — |
| 9 | Horários | Não publicados | Dias e horários da P5; horários especiais em feriados; iguais em todos os canais | Dono | P5 |
| 10 | Telefone | — | O mesmo WhatsApp do site | Dono | — |
| 11 | Site | — | `https://entreirmaosburguer.com.br/?utm_source=google&utm_medium=organic&utm_campaign=gbp` (separa o tráfego do Perfil) | Dono | — |
| 12 | Link de cardápio | — | 1 link para a página de cardápio do site, **depois** de o cardápio ficar completo (V2) | Dono | P7 |
| 13 | Cardápio no Perfil | — | Itens com preço e foto real, se o editor estiver disponível; iguais ao site (D4 para o iFood) | Dono | P7, D4 |
| 14 | Links de pedido (Entrega de comida / Retirada) | — | Site próprio como "Preferido pela empresa". Conferir se o carrinho que termina no WhatsApp é aceito ("o link precisa permitir concluir o pedido") | Dono | 2, V2 |
| 15 | Atributos (entrega, retirada etc.) | — | Marcar só o que é verdade | Dono | P-G1 |
| 16 | Descrição | — | Texto de referência abaixo, sem promoção | Orquestrador (copy parcial) → dono | D-G2 |
| 17 | Fotos | — | Logo, capa, produtos reais (os 10 burgers), fachada se houver retirada, equipe e cozinha. Nada de banco de imagens | Dono | — |
| 18 | Avaliações | Não verificadas | Pedir a **todos** os clientes reais do canal próprio, depois da entrega, sem incentivo e sem filtrar (política 7400114); responder a todas, incluindo as negativas | Equipe; fluxo E5 | E5 |
| 19 | Consistência | Duas grafias e dois @ | Mesmo nome, endereço, telefone, horário e cardápio no site, no Perfil, no Instagram (P1) e no iFood | Dono | D3, P1 |
| 20 | Leitura de resultados | — | Ações do perfil = apoio. O que decide são os pedidos confirmados com origem Google/Maps | Orquestrador | V1 |

**Descrição de referência (copy parcial, sem especialista ativo):**
> Hamburgueria artesanal da Vila Itaim, na Zona Leste de São Paulo (Itaim Paulista). Hambúrgueres no pão brioche, feitos para compartilhar com a família e os amigos. Peça pelo nosso site ou pelo WhatsApp. {Bairros atendidos: lista da P6}. {Horário: P5}.

Proibido nesse texto: "Itaim" sem "Vila" e sem "Zona Leste", promoção, prazo de entrega não informado pelo dono.

### Artefato 2. Mapa de intenções
| Intenção | Exemplos de busca (estrutura) | Tratamento |
|---|---|---|
| Pedir agora, genérico | hamburgueria delivery; hambúrguer delivery; pedir hambúrguer | **Anunciar** (grupo A) |
| Pedir agora, proximidade | hamburgueria perto de mim; hambúrguer perto de mim; hamburgueria aberta agora | **Anunciar** (grupo B), só no horário |
| Pedir agora, bairro ou região | hamburgueria vila itaim; hamburgueria itaim paulista; hamburgueria zona leste; hamburgueria + {bairro da P6} | **Anunciar** (grupo C) |
| Qualidade (artesanal) | hambúrguer artesanal delivery; hamburgueria artesanal + região | **Anunciar** (grupo D) |
| Produto existente | hambúrguer de costela delivery; hambúrguer com bacon delivery (itens PÚBLICO do cardápio) | Grupo E, **depois de P7 e V2** |
| Combo ou família | combo hambúrguer; lanche para família | **Segurar**: combos não publicados (V2, D5) |
| Marca | entre irmãos burguer(s) | **Avaliar** (Artefato 11) |
| Marca de concorrentes ou redes | nomes de redes ou de casas locais | **Não anunciar** nesta fase (negativa) |
| Marketplace | hamburgueria ifood; {nome} ifood | **Excluir** (R11; decisão do dono) |
| Informação ou receita | receita, como fazer, calorias | **Excluir** |
| Emprego ou negócio | vaga, franquia, fornecedor, atacado | **Excluir** |
| Itaim Bibi ou outra região | hamburgueria itaim bibi; faria lima | **Excluir** |
| "itaim" sozinho | hamburgueria itaim | **Não usar como palavra-chave**; decidir pelo relatório de termos |

### Artefato 3. Palavras-chave por tema (estrutura, não lista final; sem volumes)
Correspondências: `"frase"` e `[exata]`. **Sem ampla e sem IA Max** até haver conversão importada estável. As variações com e sem acento entram nas negativas, não aqui.

| Grupo | Exata | Frase | Página de destino |
|---|---|---|---|
| A. Delivery | [hamburgueria delivery] [hambúrguer delivery] [lanche delivery] | "hamburgueria delivery" "hambúrguer delivery" "pedir hambúrguer" | Cardápio do site |
| B. Perto de mim | [hamburgueria perto de mim] [hambúrguer perto de mim] | "hamburgueria perto de mim" "hamburgueria aberta" | Cardápio do site |
| C. Bairro | [hamburgueria vila itaim] [hamburgueria itaim paulista] [hamburgueria zona leste] | "hamburgueria vila itaim" "hamburgueria itaim paulista" "hambúrguer zona leste" + bairros da P6 | Cardápio + área |
| D. Artesanal | [hambúrguer artesanal delivery] [hamburgueria artesanal zona leste] | "hambúrguer artesanal" "hamburgueria artesanal" | Cardápio do site |
| E. Produto (depois de P7) | itens reais do cardápio + delivery | — | Item no cardápio |
| M. Marca (condicional) | [entre irmãos burguer] [entre irmãos burguers] | "entre irmãos burguer" | Início do site |

A geografia filtra tudo. "Perto de mim" e "delivery" sem bairro só são seguros com "Presença" e com o raio ou os bairros corretos.

### Artefato 4. Negativas (lista de negativas compartilhada, aplicada a todas as campanhas)
A ajuda diz que as negativas não se comportam como as positivas. Por isso a lista inclui à mão as variações com e sem acento, plural e grafias comuns. Correspondência indicada por bloco.

| Bloco | Termos | Correspondência | Motivo |
|---|---|---|---|
| I. Itaim Bibi e entorno | itaim bibi; itaimbibi; bibi; faria lima; juscelino kubitschek; vila olímpia / vila olimpia; joão cachoeira / joao cachoeira (rua do Itaim Bibi; **não** negativar "cachoeira" sozinho, porque a rua da loja é Cachoeira Mangaval) | frase | Homônimo geográfico. Os termos de entorno são conhecimento geográfico e devem ser validados no 1º relatório de termos · HIPÓTESE |
| I-bis. Nunca negativar | itaim; vila itaim; itaim paulista | — | Bloquearia a própria região |
| II. Outras regiões | zona sul; zona oeste; zona norte; centro; nomes de municípios e bairros **fora** da P6 que aparecerem nos termos | frase | Fora da área. Lista final só depois da P6; não negativar municípios vizinhos antes disso |
| III. Informação ou receita | receita; receitas; como fazer; como faz; caseiro; ingredientes; calorias; molho para hambúrguer; blend; ponto da carne | frase | Sem intenção de compra (nicho) |
| IV. Emprego ou negócio | vaga; vagas; emprego; trabalhe conosco; salário; chapeiro; franquia; fornecedor; atacado; distribuidor; congelado; curso; máquina; equipamento | frase | Sem intenção de compra (nicho) |
| V. Marketplace | ifood; i food; rappi; 99food; 99 food; aiqfome | frase | R11: verba própria não leva para o marketplace. Manter ou retirar é decisão do dono |
| VI. Redes e concorrentes | mcdonalds; mc donalds; méqui; burger king; bk; madero; habibs; outback; nomes de casas locais que aparecerem nos termos | frase | Não disputar a marca de terceiros nesta fase; quem busca a rede quer a rede. Uso como negativa é permitido (política 6118) |
| VII. Oferta inexistente | cupom; código promocional; grátis; gratis; frete grátis; rodízio; buffet; self service; vegano; vegetariano (confirmar na P7) | frase | R10, sem desconto; itens que não existem no cardápio público |
| VIII. Horário inexistente | 24 horas; madrugada; café da manhã | frase | Condicional à P5 |
| IX. Homônimos do nome (só para a campanha de marca) | filme; novela; série; livro; música; letra; frases; mensagem; pizzaria; padaria; açougue; oficina; auto peças; materiais de construção | frase | "Entre Irmãos" é expressão e nome comum · HIPÓTESE, validar nos termos |
| X. Eventos | food truck; aluguel; festa; casamento; evento | frase | Fora do modelo (delivery) |

**Rotina:** revisar o relatório de termos de pesquisa toda semana. Termo com gasto e sem intenção de compra vira negativa; termo bom vira palavra-chave exata.

### Artefato 5. Geografia
1. **Ponto de partida:** Rua Cachoeira Mangaval, 454, depois de confirmar o CEP.
2. **Método preferido:** segmentar os **bairros ou distritos da P6** que a interface aceitar como local (a disponibilidade depende do país; conferir na interface).
3. **Alternativa:** **raio** = menor raio que cobre o bairro mais distante da P6 (mínimo de 1 km, Ajuda 1722043), com **exclusão** das áreas dentro do raio que não são atendidas (a exclusão só aceita "Presença"). O valor do raio sai da P6; nenhum valor é proposto aqui.
4. **Opção de segmentação: "Presença"** ("pessoas que estão ou costumam frequentar as regiões segmentadas"). Justificativa: o pedido é entregue fisicamente; "Presença ou interesse" (o padrão, recomendado pelo Google) inclui quem só demonstra interesse pela região, o que para delivery é clique sem possibilidade de entrega. Os nomes foram conferidos na Ajuda 1722038 em 2026-12-12.
5. **Exclusão por local:** desnecessária para o Itaim Bibi (fica fora do raio), mas sem custo de manter. Opção "Presença".
6. **IA Max desligado:** com ele, o lugar citado na busca tem prioridade sobre a localização do usuário (Ajuda 1722043). Isso reabriria o risco do "Itaim".
7. **Verificação:** relatório de locais e termos na 1ª semana. Clique de fora da área com "Presença" = revisar a configuração.

### Artefato 6. Programação (condicionada a P5 e C_ociosa)
| Janela | Regra | Origem |
|---|---|---|
| Início | Abertura da cozinha para pedidos (P5) | DECLARADO (P5) |
| Fim | Horário do último pedido aceito (P5); nunca depois | DECLARADO (P5) |
| Pico com cozinha cheia | **Sem anúncio** (R6), se C_ociosa = 0 | DECLARADO (P5) |
| Janelas com C_ociosa > 0 | Anunciar; ajustar o lance só depois de ter dados por horário | ESTIMADO (C_ociosa = capacidade/h × horas − pedidos médios) |
| Dias fechados | Sem anúncio | DECLARADO (P5) |

Até 6 programações por dia por campanha (Ajuda 6372656). Conferir o fuso da conta (São Paulo) ao criá-la. O Perfil mostra os mesmos horários.

### Artefato 7. Conversão e lance inicial (especificação; implementação = tracking, Fase 2, sem especialista ativo)
**Conversão principal (a que decide e, no futuro, alimenta o lance):** "Pedido confirmado (importado)", com o valor do pedido, contada quando o caixa registra o pedido como confirmado (pago ou entregue, conforme a D1).

**Caminho de dados proposto:**
1. Codificação automática ligada na conta (exigência da importação off-line, Ajuda 7012522).
2. O site captura o GCLID da URL e o guarda **só com consentimento de cookies**.
3. O botão "Finalizar no WhatsApp" do carrinho gera um **código curto do pedido** no texto pré-preenchido (ex.: "Pedido G-1234"). O site guarda código + GCLID + data e hora em `data/imports/`, nunca no Git.
4. O caixa registra o código ao confirmar o pedido (data e hora da confirmação + valor).
5. Importação periódica do registro (GCLID + nome da conversão + data e hora + valor) pela Central de dados ou pela API Data Manager (rota indicada desde 15/06/2026, Ajuda 2998031), dentro de 90 dias do clique.
6. Conferência: comparar com a origem declarada "Google" no caixa (DECLARADO), sempre reportada à parte (R17).

**Conversões de apoio (observação; nunca decidem nem alimentam o lance):** clique no botão do WhatsApp, ligação, rotas, ações do Perfil. Configurá-las como não principais; conferir o nome atual da opção na interface quando implementar.

**Lance inicial:** **CPC manual**, por grupo e palavra-chave. Alternativa aceitável: Maximizar cliques com limite de CPC máximo. Não usar o CPC otimizado (descontinuado em Pesquisa, segundo a Ajuda 2472725 em inglês).
- Teto lógico de lance (ESTIMADO quando preenchido): **CPC_max ≤ CPP_max_próprio × TC**, com CPP_max_próprio = M_próprio × f e TC = pedidos confirmados ÷ cliques.
- Sem TC conhecida, o 1º lance é o menor que dá impressões nos termos dos grupos B e C (leitura na própria conta, RASTREADO). Recalcular CPC_max assim que houver TC observada.
- **Verba de teste** (Artefato 6 da ENT-02): Verba_teste ≤ min(verba autorizada; CPP_max_próprio × N_teste), com N_teste ≤ Σ C_ociosa do período.
- **Regra de parada:** pausar e revisar se o investimento acumulado ≥ k × CPP_max_próprio sem nenhum pedido confirmado atribuído. O dono define k (D-G4); valores de 2 a 3 são `HIPÓTESE` de regra, não benchmark.
- **Migração para Maximizar conversões e depois CPA desejado:** só com a importação estável e um volume mínimo definido com o tracking na Fase 2. A ajuda consultada não define número mínimo.

### Artefato 8. Anúncios de referência (copy parcial, sem especialista ativo)
Formato: anúncio responsivo de pesquisa (conferir os limites de caracteres na interface; os textos abaixo foram escritos para títulos ≤ 30 e descrições ≤ 90). Só fatos `PÚBLICO` do site ou do dono. Proibido: desconto, frete grátis, prazo de entrega não informado, urgência falsa, marca de terceiros, "Itaim" sem "Vila".

**Títulos:**
1. Hambúrguer Artesanal
2. Vila Itaim, Zona Leste
3. {Grafia D3}, ex.: Entre Irmãos Burguer
4. Peça pelo Site ou WhatsApp
5. Hamburgueria na Zona Leste
6. Burger 120 g no Brioche
7. Feito Para Compartilhar
8. 10 Hambúrgueres no Cardápio (conferir no dia)
9. A Partir de R$ 25,90 (preço PÚBLICO de 2026-12-12; conferir no dia)
10. Cardápio Com Preços no Site (depois de V2)
11. Delivery na Vila Itaim (só depois da P6)
12. Peça o Seu Agora (a programação garante que a loja está aberta)

Fixar o título 2 na posição 1 ou 2, para separar do Itaim Bibi.

**Descrições:**
1. Hambúrguer artesanal no brioche, feito na Vila Itaim, Zona Leste. Veja o cardápio e peça.
2. Do Pão Nosso ao Mais Que Abundante: 10 burgers artesanais. Peça pelo site ou WhatsApp.
3. Feito para compartilhar com a família e os amigos. Hamburgueria artesanal da Zona Leste.
4. Entregamos em {bairros da P6}. Aberto {dias e horários da P5}. Taxa e cardápio no site. (condicional)

**Recursos:**
- **Sitelinks:** Cardápio · Pedir pelo WhatsApp (página do site que abre o WhatsApp com código e GCLID; **não** usar link wa.me direto, que perde o GCLID) · Área de entrega (depois da P6) · Nossa história.
- **Frases de destaque:** Artesanal · Pão brioche · Peça pelo site · Vila Itaim, Zona Leste.
- **Local:** vincular o Perfil verificado (Ajuda 2404182).
- **Chamada:** só se a loja aceitar pedido por telefone, e só no horário.
- **Mensagem (WhatsApp direto):** fora do T1; entra só no T2 (exige verificação do anunciante; o título não pode citar a plataforma).
- **URL final:** cardápio do site + `utm_source=google&utm_medium=cpc&utm_campaign=pesquisa-local&utm_content={grupo}`.

### Artefato 9. Plano de testes
| Teste | Hipótese | Variável | Métrica | Duração | Critério de sucesso | Pré-condição |
|---|---|---|---|---|---|---|
| T0 | HG1 | Perfil completo (antes e depois) | Pedidos confirmados com origem Google/Maps (DECLARADO) | 4 semanas · HIPÓTESE | Acima da base | V1 rodando |
| T1 | HG2, HG4 | Pesquisa local, grupos A a D, CPC manual | Custo por pedido confirmado; TC por grupo | Até N_teste ou regra de parada | CPP ≤ CPP_max_próprio | R9 + V1 a V6 + Artefato 7 implementado |
| T2 | HG3 | Recurso de mensagem × caminho pelo site | Custo por pedido confirmado por caminho | Depois do T1 | Menor CPP vence | Conversão do recurso de mensagem documentada e ligada ao pedido confirmado |
| T3 | HG5 | Campanha de marca | Pedidos de marca incrementais × comissão evitada | Só se o Artefato 11 indicar | Ver Artefato 11 | Terceiros na busca da marca |
| T4 | — | Ajuste de lance por horário | CPP por janela | Depois do T1 com dados por horário | Menor CPP nas janelas com C_ociosa | Dados do T1 |

Todo teste é registrado no histórico com hipótese, métrica, duração, investimento, critério, resultado e conclusão (`marketing-standards.md`).

### Artefato 10. Briefing de campanha (`templates/campaign-brief.md`, alteração preparada condicionada)
1. **Contexto:** entre-irmaos / hamburgueria · ENT-04 · captar a demanda "pedir agora" no canal próprio · gargalo: mensuração e fricção (H1) · evidência: hipótese.
2. **Objetivo:** pedidos confirmados no canal próprio · meta: CPP ≤ CPP_max_próprio · origem da meta: fórmula, P4 e D2 · indicador principal: custo por pedido confirmado · apoio: TC, % de desperdício.
3. **Público e região:** quem busca pedir agora · raio ou bairros da P6 a partir do endereço, opção "Presença" · cobertura confirmada: **não (P6)** · exclusões: Artefatos 4 e 5.
4. **Oferta:** cardápio público, sem desconto · autorizada: só os preços do site; outras ofertas = D5 · margem: PENDENTE (P4), por isso **não escala**.
5. **Estrutura:**

| Plataforma | Campanha | Objetivo | Grupo | Segmentação | Anúncios | Orçamento diário | Origem do orçamento |
|---|---|---|---|---|---|---|---|
| Google Ads | Pesquisa – Local – Pedir agora | Pesquisa (rede de Pesquisa apenas; parceiros e Display desligados) | A Delivery · B Perto de mim · C Bairro · D Artesanal | P6, "Presença", programação P5 e C_ociosa, negativas I a VIII e X | 1 RSA por grupo (Artefato 8) + recursos | Verba_teste ÷ dias do teste | Fórmula; V6 (autorização escrita) |
| Google Ads | Marca | — | — | — | — | — | Não criar (Artefato 11) |

6. **Mensuração:** "Pedido confirmado (importado)" · venda confirmada pelo caixa com o código do pedido · UTMs do Artefato 8 · janela: até 90 dias do clique (limite de importação).
7. **Capacidade:** PENDENTE (P5) · cabe na capacidade: só em janelas com C_ociosa > 0.
8. **Testes:** T1 (Artefato 9).
9. **Riscos e como desfazer:** cliques fora da área → revisar a opção de local e as negativas; desfazer = pausar a campanha. Gasto sem pedido → regra de parada k; desfazer = pausar. Capacidade estourada → tirar a janela da programação.
10. **Aprovação:** [ ] aprovado por · data · `clients/entre-irmaos/history/approvals/APR-...` (agentes não criam registro com status aprovado).

### Artefato 11. Avaliação da campanha de marca
- **Evidência pública:** duas buscas na web pelo nome não trouxeram nenhum terceiro ranqueando para a marca · `PÚBLICO` · 2026-12-12. A ferramenta não mostra anúncios nem a página de resultados local do Google, então é inconclusivo.
- **Recomendação:** **não criar agora.**
- **Verificação (dono, 1 semana):** buscar "{grafia D3}" e "entre irmãos hamburgueria" no celular, dentro da área, em 3 horários de funcionamento em dias diferentes. Registrar: (a) há anúncio de concorrente ou do iFood? (b) o que aparece acima do site? (c) o Perfil aparece?
- **Critério para criar (T3):** só se houver anúncios de terceiros, ou o iFood acima do site, **e** CPC_marca ÷ TC_marca < (M_próprio − M_iFood) × fração de pedidos que iriam para o iFood (incrementalidade). Sem P4, não decide. Negativas IX obrigatórias.

### Artefato 12. Performance Max: fora
Fica fora até: (1) a pesquisa provar CPP ≤ CPP_max_próprio; (2) a importação do pedido confirmado estar estável; (3) as negativas e a geografia estarem maduras. Motivo: a otimização é automática sobre a conversão informada; sem pedido confirmado importado, ela otimizaria clique ou conversa (viola R1 e R16).

---
**Fontes oficiais e públicas consultadas (2026-12-12):**
- [Opções avançadas de local, Ajuda Google Ads 1722038](https://support.google.com/google-ads/answer/1722038?hl=pt-BR)
- [Segmentar por localizações geográficas (raio, exclusões, IA Max), Ajuda 1722043](https://support.google.com/google-ads/answer/1722043?hl=pt-BR)
- [Visão geral de segmentação geográfica, Ajuda 2453995](https://support.google.com/google-ads/answer/2453995?hl=pt-BR)
- [Tipos de correspondência, Ajuda 7478529](https://support.google.com/google-ads/answer/7478529?hl=pt-BR)
- [Estratégia de lances por meta, Ajuda 2472725 (pt-BR)](https://support.google.com/google-ads/answer/2472725?hl=pt-BR) e [versão em inglês](https://support.google.com/google-ads/answer/2472725?hl=en)
- [Lances automáticos, Ajuda 2979071](https://support.google.com/google-ads/answer/2979071?hl=en)
- [Conversões off-line com GCLID, Ajuda 7012522](https://support.google.com/google-ads/answer/7012522?hl=pt-BR)
- [Sobre importações de conversões off-line, Ajuda 2998031](https://support.google.com/google-ads/answer/2998031?hl=pt-BR)
- [Diretrizes de importação off-line, Ajuda 15081888](https://support.google.com/google-ads/answer/15081888?hl=pt-BR)
- [Recursos de mensagem, Ajuda 14888522](https://support.google.com/google-ads/answer/14888522?hl=pt-BR)
- [Recursos de local, Ajuda 2404182](https://support.google.com/google-ads/answer/2404182?hl=pt-BR)
- [Recursos de anúncio, Ajuda 7331111](https://support.google.com/google-ads/answer/7331111?hl=pt-BR)
- [Programação de anúncios, Ajuda 6372656 (es-419)](https://support.google.com/google-ads/answer/6372656?hl=es-419)
- [Política de marcas registradas, 6118](https://support.google.com/adspolicy/answer/6118?hl=pt-BR)
- [Links do Perfil da Empresa, 6218037](https://support.google.com/business/answer/6218037?hl=pt-BR) e [13769188](https://support.google.com/business/answer/13769188?hl=pt-BR)
- [Área de cobertura do Perfil, 9157481](https://support.google.com/business/answer/9157481?hl=pt-BR)
- [Política de conteúdo de contribuição (avaliações), 7400114](https://support.google.com/contributionpolicy/answer/7400114?hl=pt-BR)
- [Google Blog: "Pedir Online" para restaurantes no Brasil](https://blog.google/intl/pt-br/produtos/novos-recursos-na-busca-do-google-melhoram-experiencia-entre-restaurantes-e-plataformas-de-delivery/)
- Evidência do homônimo: [Guia da Semana, novidade no Itaim](https://www.guiadasemana.com.br/restaurantes/noticia/hamburgueria-de-masterchefs-e-novidade-no-itaim); [Guia da Semana, All In Burger no Itaim Bibi](https://www.guiadasemana.com.br/restaurantes/noticia/sucesso-no-abc-all-in-burger-inaugura-filial-no-bairro-itaim-bibi); [BaresSP, hamburguerias](https://www.baressp.com.br/estabelecimentos/hamburguerias)

**Pontos de atenção do especialista:** (1) divergências na documentação do Google (CPC otimizado descrito em pt-BR e descontinuado em en; 10 ou 20 links de pedido por categoria); (2) perguntas novas para o dono: P-G1 e D-G2 a D-G4; (3) Business Profile "não verificado", não "inexistente".

---

## Validação do orquestrador (2026-12-12)
| Verificação | Resultado |
|---|---|
| Nove campos do protocolo + referência a PED-04, ENT-01 e ENT-02 | OK |
| Orçamento, CPC, raio, volume de busca em reais ou números | Nenhum inventado. Verba e lance só como fórmula (CPC_max ≤ CPP_max × TC) |
| Números com rótulo | OK. Único preço citado (R$ 25,90) é `PÚBLICO` do site com aviso "conferir no dia"; k = 2 a 3 marcado `HIPÓTESE` |
| Clique, ligação, rota tratados como pedido | Não. Conversão principal = pedido confirmado importado; demais como apoio |
| Business Profile antes da pesquisa paga | OK (Fase A → Fase B; R9) |
| Vila Itaim × Itaim Bibi | OK. Opção "Presença", IA Max desligado, bloco de negativas I, "itaim"/"vila itaim"/"itaim paulista" protegidos; evidência pública do homônimo citada |
| Mensuração antes de verba | OK (Fase B depende de V1–V6 e do Artefato 7) |
| Avaliações | OK. Pedir a todos, sem incentivo, sem filtrar (política 7400114) |
| iFood | OK. Recomenda manter links de terceiros visíveis; ocultar é decisão do dono |
| Documentação oficial | OK, com datas e divergências registradas |
| **Ressalva 1: nível de ação** | ENT-04 declara `preparar_alteracao`; ENT-03 declara `recomendar` para a mesma situação (estrutura bloqueada por V1–V6). O PED permitia os dois. No plano consolidado, ambos os planos de mídia ficam como **rascunho condicionado**: só viram alteração preparada (com antes/depois exigido pela `approval-policy.md`) na Rodada 1 |
| **Ressalva 2: título "Burger 120 g no Brioche"** | Vale para 8 dos 10 itens; o Sabor da Graça (frango) não tem peso publicado e o Benção da Casa é linguiça de 130 g · `PÚBLICO` · `BUSINESS.md`. Ajustar o título para não generalizar (copy sem especialista ativo) |
| **Ressalva 3: C_ociosa** | O Artefato 6 usa a fórmula original da ENT-02; no consolidado vale a versão ampliada da ENT-03 (mínimo entre cozinha, entrega e atendimento) |
| **Ressalva 4: padrão de códigos e UTM** | ENT-03 usa código por anúncio (A1, V1…) e `utm_source=meta`; ENT-04 usa código por pedido (G-1234) e `utm_source=google&utm_medium=cpc`. Conceitos complementares, mas precisam de um padrão único (um código de pedido que carregue canal e campanha). Unificação no plano consolidado |
| **Ressalva 5: novas perguntas** | P-G1 e D-G2 a D-G4 entram na lista de próximos passos do consolidado, junto com P1–P12 e D1–D5 |
