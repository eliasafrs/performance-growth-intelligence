# Protocolo de entrega entre especialistas

> **Versão:** 0.1.0

Este documento define como o `growth-orchestrator` pede trabalho a um especialista e como o especialista devolve o resultado. Todo especialista usa este formato, para que o orquestrador consiga comparar, validar e consolidar entregas de áreas diferentes.

Há dois blocos:

- **PEDIDO**: do orquestrador para um especialista.
- **ENTREGA**: do especialista de volta ao orquestrador.

Os blocos são Markdown com um cabeçalho YAML. Assim o mesmo formato serve para leitura humana hoje e para leitura por máquina quando houver backend (Fase 5), sem reescrever as Skills.

---

## 1. Classificação de dados

Todo número, fato ou afirmação sobre o cliente, o mercado ou a concorrência leva um rótulo de origem. Sem rótulo, o dado não pode ser usado em recomendação.

| Rótulo | Significado | Exemplo |
|---|---|---|
| `CONFIRMADO` | Informado e validado pelo cliente ou por registro comercial (venda, contrato, pedido pago). | "42 contratos ativados em novembro (relatório do ERP)" |
| `RASTREADO` | Medido por ferramenta de rastreamento ou plataforma (GA4, Pixel, gerenciador de anúncios). | "318 leads no Meta Ads, 1–30/11" |
| `DECLARADO` | Informado pelo cliente sem documento de apoio, ou atribuição declarada pelo lead ("vi no Instagram"). | "Ticket médio de R$ 58, segundo o sócio" |
| `ESTIMADO` | Calculado pelo especialista a partir de outros dados, com a conta explícita. | "CAC ≈ R$ 210 (R$ 8.400 ÷ 40 contratos)" |
| `HIPÓTESE` | Suposição a testar. Nunca serve de base para gasto sem teste. | "O público de bairros vizinhos deve converter melhor" |
| `PÚBLICO` | Informação pública de terceiros, com fonte e data. | "Concorrente anuncia plano de 500 Mb a R$ 99 (site, 2026-12-10)" |

Regras:

- Atribuição de vendas sempre separa **declarada**, **rastreada** e **estimada** (item 2.3 da especificação).
- Benchmark de mercado só entra como `PÚBLICO`, com fonte e data. Benchmark sem fonte é proibido.
- Um `ESTIMADO` mostra a conta. Um `HIPÓTESE` mostra como será testado.

## 2. Bloco PEDIDO (orquestrador → especialista)

```markdown
---
tipo: PEDIDO
id: PED-{cliente}-{AAAAMMDD}-{nn}        # ex.: PED-entre-irmaos-20261212-01
cliente: {slug do cliente}                 # um único cliente por pedido
especialista: {nome-da-skill}
etapa_metodologia: [1-14]                  # etapas do item 14 da especificação
nivel_de_acao_maximo: analisar | recomendar | preparar_alteracao
prazo_relativo: nesta_sessao | proxima_sessao
depende_de: [ids de outras entregas, se houver]
---

## Pergunta
{A pergunta de negócio que o especialista deve responder, em uma ou duas frases.}

## Contexto
{O que o orquestrador já sabe e que importa para esta pergunta: objetivo do cliente,
gargalo suspeito, restrições operacionais e financeiras.}

## Dados fornecidos
| Dado | Valor | Origem | Fonte |
|---|---|---|---|
| ... | ... | CONFIRMADO / RASTREADO / ... | arquivo, conversa, data |

## Lacunas conhecidas
- {dado que falta e se o especialista deve parar ou seguir sem ele}

## Escopo
- Incluir: {...}
- Fora do escopo: {...}

## Formato esperado
{Artefatos específicos que o orquestrador precisa, além da entrega padrão.}
```

## 3. Bloco ENTREGA (especialista → orquestrador)

Toda entrega tem os nove campos do protocolo de comunicação definido em `docs/decisions/0004-definicoes-da-v1.md`: **contexto, diagnóstico, dados utilizados, recomendações, justificativas, hipóteses, riscos, indicadores e próxima ação**. O modelo para preencher está em `templates/specialist-delivery.md`.

```markdown
---
tipo: ENTREGA
id: ENT-{mesmo sufixo do pedido}
responde_a: PED-...
cliente: {slug}
especialista: {nome-do-agente}
status: completa | parcial | bloqueada
confianca: alta | media | baixa
nivel_de_acao: analisar | recomendar | preparar_alteracao
requer_aprovacao: sim | nao
---

## Resumo executivo
{Três a cinco linhas: o que foi encontrado, o que recomendar, impacto esperado em vendas, receita ou margem.}

## 1. Contexto
{A pergunta recebida, o objetivo de negócio, as restrições operacionais e financeiras consideradas.}

## 2. Diagnóstico
{O que os dados mostram na área do especialista, o problema identificado e a oportunidade.
Nível de evidência: confirmado | provável | hipótese.}

## 3. Dados utilizados
| Dado | Valor | Origem | Fonte | Período |
|---|---|---|---|---|

## 4. Recomendações
| # | Recomendação | Plano de execução | Recursos | Nível de ação | Requer aprovação? |
|---|---|---|---|---|---|

## 5. Justificativas
| # | Por que esta recomendação | Dados que a sustentam | Alternativa descartada e motivo |
|---|---|---|---|

## 6. Hipóteses
| Hipótese | Como testar | Métrica | Duração | Critério de sucesso |
|---|---|---|---|---|

## 7. Riscos
| Risco | Probabilidade | Impacto | Mitigação |
|---|---|---|---|

## 8. Indicadores
| Indicador | Tipo (negócio / apoio) | Linha de base e origem | Meta | Prazo |
|---|---|---|---|---|

## 9. Próxima ação
- **O quê:** · **Quem:** {agente, orquestrador ou responsável} · **Depende de:** · **Quando:**

## Lacunas
| Dado que falta | Impacto na recomendação | Quem pode fornecer |
|---|---|---|

## Dependências e conflitos
- {Onde esta entrega depende de outro especialista ou pode conflitar com ele.}

## Aprovações necessárias
- [ ] {Ação que precisa de aprovação explícita antes de qualquer execução}

## Artefatos
{Entregáveis prontos para uso: estruturas de campanha, mensagens, briefings, checklists.}
```

### Correspondência com o padrão de recomendação em nove partes

| Padrão estratégico (`marketing-standards.md`) | Campo da entrega |
|---|---|
| Diagnóstico, Problema, Oportunidade | 2. Diagnóstico |
| Estratégia recomendada, Plano de execução, Recursos | 4. Recomendações |
| Indicadores de sucesso | 8. Indicadores |
| Riscos | 7. Riscos |
| Próximos passos | 9. Próxima ação |

### Quando usar cada status

- **completa**: respondeu à pergunta com os dados disponíveis.
- **parcial**: respondeu parte; as lacunas dizem o que falta para o resto.
- **bloqueada**: faltou o mínimo para começar. A entrega lista só contexto, lacunas e o motivo. Nunca preencher com suposições para evitar um bloqueio.

## 4. Consolidação (orquestrador → usuário)

Depois de receber as entregas, o orquestrador produz um **PLANO CONSOLIDADO**, descrito na agente `growth-orchestrator` (seção 8), no modelo `templates/strategic-plan.md`. O plano cita as entregas pelos ids, para que cada recomendação seja rastreável até o especialista que a fez.

## 5. Onde os blocos ficam

Cada sessão de trabalho com um cliente gera uma pasta:

```text
clients/{cliente}/history/{AAAA-MM-DD}-{tema}/
├── 00-briefing.md          ← pedido do usuário e diagnóstico inicial
├── PED-...-01.md / ENT-...-01.md
├── PED-...-02.md / ENT-...-02.md
└── 99-plano-consolidado.md
```

Isso mantém o histórico exigido pelo item 13 ("documentar decisões", "manter histórico de experimentos") sem banco de dados.
