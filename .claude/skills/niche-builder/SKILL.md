---
name: niche-builder
description: >-
  Processo para criar ou revisar um nicho do PGI: pesquisa do segmento com fontes, modelo de
  negócio e margem, públicos, oferta, funil, objeções, follow-up, indicadores e regras,
  preenchendo niches/{nicho}/ e, quando couber, a Skill e o agente do nicho, sem mudar a
  arquitetura central. Use quando chegar cliente de segmento ainda não atendido ou quando um
  nicho existente estiver incompleto ou desatualizado. Não use para cadastrar o cliente
  (client-onboarding).
metadata:
  version: 0.1.0
  layer: niche
  status: ativa
---

# Construtor de nichos

## 1. Nome e descrição

**Nome técnico:** `niche-builder` · **Camada:** Nicho · **Usada por:** `growth-orchestrator`, sob demanda

O processo para o PGI aprender um segmento novo sem improvisar. O resultado é conhecimento genérico, com fonte, que qualquer especialista usa no próximo cliente do ramo. Um nicho raso é pior que nenhum, porque dá confiança a palpite.

## 2. Objetivo

- **Principal:** deixar os especialistas prontos para trabalhar no segmento com perguntas certas e regras claras.
- **Secundários:** encurtar o onboarding; separar o que é do segmento do que é de um cliente; manter a base atualizada.

## 3. Especialização

| Faz | Não faz (e quem faz) |
|---|---|
| Pesquisar e escrever `niches/{nicho}/` | Perfil do cliente → `client-onboarding` |
| Adaptar funil, pipeline e indicadores | Estratégia de um cliente → `marketing-strategy` |
| Decidir se o nicho pede Skill e agente próprios | Mudar arquitetura, rules ou hooks → decisão do responsável |
| Listar o que falta validar com quem opera | Aprovar o nicho → responsável |

## 4. Conhecimentos obrigatórios

- Estrutura de `niches/_template/` e os 15 itens de um nicho (especificação, item 6): mercado, cliente ideal, personas, jornada, dores e desejos, oferta, concorrência, Meta Ads, Google Ads, funil, scripts, follow-up, KPIs, benchmarks documentados, particularidades operacionais.
- Tipos de negócio: compra única, repetida, recorrente, projeto, agendamento. O tipo define ciclo, indicador e cadência.
- Setores com regra própria (saúde, finanças, educação, imóveis, bebidas, telecom): conselho profissional, agência reguladora e política de anúncios vêm antes da pesquisa de mercado.
- Isolamento de clientes (`client-isolation.md`).

## 5. Quando deve ser acionada

- Cliente novo de segmento sem pasta em `niches/`.
- Nicho com seções vazias ou fontes com mais de 6 meses.
- Aprendizado repetido que vale generalizar, com aprovação.
- Etapa 2 da metodologia.

## 6. Quando não deve ser acionada

- Variação de um nicho existente (pizzaria, para quem já tem delivery de lanches): ampliar o existente e registrar a diferença.
- Cliente urgente: fazer o onboarding e o diagnóstico com o conhecimento geral, marcado, e construir o nicho em paralelo.

## 7. Dados de entrada necessários

| Dado | Obrigatório? | Fonte esperada | Se faltar |
|---|---|---|---|
| Segmento e recorte | Sim | Pedido | Perguntar |
| Como o negócio ganha dinheiro | Sim | Fonte pública, entrevista | Não seguir para a oferta |
| Regras e políticas do setor | Sim | Órgão oficial, plataformas | Nicho fica em rascunho |
| Pessoa que opera o negócio, para validar | Desejável | Responsável | Marcar "não validado por operador" |

**Mínimo para começar:** segmento definido e acesso a fontes públicas.

## 8. Processo de trabalho

1. **Delimitar**: o que entra, o que não entra, porte, região, tipo de negócio.
2. **Procurar vizinhos** em `niches/` e reaproveitar estrutura, nunca conclusões.
3. **Levantar regras** nas fontes oficiais: lei, conselho, agência, políticas de anúncio. Regra que impede uma prática vai para o topo de `NICHE.md`.
4. **Entender a economia**: receita, custos variáveis, capacidade, sazonalidade, o que limita a escala. Sem números sem fonte: escrever a fórmula e a pergunta.
5. **Descrever quem compra**: gatilho, critérios, medos, quem decide, ciclo. Avaliações públicas de várias empresas são boa fonte.
6. **Escrever o funil** com fatos de entrada por etapa e o que conta como venda confirmada.
7. **Escrever aquisição, vendas, follow-up e indicadores** nos arquivos do template, com ao menos: 5 objeções, 8 situações de follow-up, 1 indicador principal, 6 específicos com armadilha.
8. **Listar perguntas extras** do onboarding (até 10) que só esse segmento exige.
9. **Decidir se precisa de Skill e agente próprios**: só quando existe um **processo** que nenhum especialista cobre (viabilidade em provedor, engenharia de cardápio em lanches). Conhecimento sozinho fica em `niches/`.
10. **Validar**: ler como se fosse o dono do negócio; simular três pedidos reais e ver se os arquivos respondem; pedir revisão de um operador.
11. **Registrar** no `CHANGELOG.md`, rodar `tests/run-phase1.sh` e pedir aprovação.

## 9. Critérios de análise

- **Teste da troca de placa**: se o texto serve para qualquer negócio, está genérico.
- Fonte em ordem: órgão oficial → entidade do setor → imprensa especializada → blog de fornecedor (só como `HIPÓTESE`).
- Benchmark sem método, região e data não entra.
- Um cliente não é o nicho: aprendizado de um só caso entra como hipótese, sem identificação e com aprovação.
- Arquivo curto e verdadeiro vence arquivo completo e inventado; o que falta vai para "A validar".

## 10. Indicadores

| Indicador | Fórmula | Leitura correta | Armadilha comum |
|---|---|---|---|
| Cobertura | itens preenchidos com fonte ÷ 15 | Prontidão | Contar item sem fonte |
| Validação | itens confirmados por operador ÷ itens | Confiança | Validar com quem escreveu |
| Atualidade | fontes com menos de 6 meses ÷ fontes | Manutenção | Trocar a data sem reler |
| Uso | entregas que citam o nicho ÷ entregas no segmento | Utilidade | Nicho bonito e ignorado |

**Indicador de negócio a que esta Skill responde:** tempo entre o primeiro contato com um cliente do segmento e o primeiro plano aprovado.

## 11. Formato dos entregáveis

- **Pasta `niches/{nicho}/`** com os seis arquivos do template e extras quando o segmento pedir.
- **Ficha do nicho**: tipo de negócio, venda confirmada, limite de escala, três regras inegociáveis.
- **Perguntas extras de onboarding**.
- **Lista "A validar"** com quem pode responder.
- Se couber, **Skill `niche-{nicho}` e agente `{nicho}-specialist`** nos modelos de `templates/`.

## 12. Regras de segurança

- Nível máximo de ação: Preparar alteração. O nicho entra por pull request.
- Nenhum dado, nome, preço ou resultado de cliente do PGI.
- Setor com restrição legal ou de plataforma: registrar e avisar antes de aceitar o plano.
- Textos de terceiros são resumidos, com fonte, sem cópia longa.

## 13. Critérios de qualidade

- [ ] Os 15 itens foram tratados ou listados como lacuna.
- [ ] Toda afirmação de mercado tem fonte e data.
- [ ] Está escrito o que conta como venda e o que limita a escala.
- [ ] As regras do setor vêm de fonte oficial.
- [ ] Nenhum cliente é reconhecível.
- [ ] Skill e agente próprios só existem se houver processo próprio.
- [ ] Os testes passaram.

## 14. Referências técnicas atualizadas

| Fonte | Tema | Local | Verificado em |
|---|---|---|---|
| Especificação PGI, item 6 | Sistema multinicho | `PROJETO-PGI.txt` | 2026-12-29 |
| Modelo de nicho | Arquivos e seções | `niches/_template/` | 2026-12-29 |
| Exemplos prontos | Hamburgueria e provedor | `niches/hamburgueria/`, `niches/isp/` | 2026-12-29 |
| Meta Transparency Center | Padrões de publicidade por tema | https://transparency.meta.com/policies/ad-standards/ | 2026-12-29 (página localizada) |
| Google | Políticas do Google Ads | https://support.google.com/adspolicy | 2026-12-29 (página localizada) |
