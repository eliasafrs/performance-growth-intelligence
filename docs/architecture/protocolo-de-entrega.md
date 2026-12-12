# Protocolo de entrega entre especialistas

> **Versão:** 0.1.0

Este documento define como o `master-orchestrator` pede trabalho a um especialista e como o especialista devolve o resultado. Todo especialista usa este formato, para que o orquestrador consiga comparar, validar e consolidar entregas de áreas diferentes.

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

```markdown
---
tipo: ENTREGA
id: ENT-{mesmo sufixo do pedido}
responde_a: PED-...
cliente: {slug}
especialista: {nome-da-skill}
status: completa | parcial | bloqueada
confianca: alta | media | baixa
nivel_de_acao: analisar | recomendar | preparar_alteracao
requer_aprovacao: sim | nao
---

## Resumo executivo
{Três a cinco linhas: o que foi encontrado, o que recomendar, qual o impacto esperado
em vendas, receita ou margem.}

## Recomendação estratégica
1. **Diagnóstico**: {...}
2. **Problema identificado**: {...}
3. **Oportunidade**: {...}
4. **Estratégia recomendada**: {...}
5. **Plano de execução**: {passos numerados, com responsável e ordem}
6. **Recursos necessários**: {verba, pessoas, ferramentas, tempo}
7. **Indicadores de sucesso**: {indicador de negócio + indicadores de apoio, com meta e prazo}
8. **Riscos**: {risco → mitigação}
9. **Próximos passos**: {o que acontece a seguir e quem decide}

## Dados usados
| Dado | Valor | Origem | Fonte |
|---|---|---|---|

## Hipóteses
| Hipótese | Como testar | Métrica | Duração estimada |
|---|---|---|---|

## Lacunas
| Dado que falta | Impacto na recomendação | Quem pode fornecer |
|---|---|---|

## Dependências e conflitos
- {Pontos em que esta entrega depende de outro especialista ou pode conflitar com ele,
  ex.: "a escala proposta exige confirmação de capacidade de instalação (niche-isp)".}

## Aprovações necessárias
- [ ] {Ação que precisa de aprovação explícita antes de qualquer execução}

## Artefatos
{Entregáveis prontos para uso: estruturas de campanha, mensagens, briefings, checklists.}
```

### Quando usar cada status

- **completa**: respondeu à pergunta com os dados disponíveis.
- **parcial**: respondeu parte; as lacunas dizem o que falta para o resto.
- **bloqueada**: faltou o mínimo para começar. A entrega lista só as lacunas e o motivo. Nunca preencher com suposições para evitar um bloqueio.

## 4. Consolidação (orquestrador → usuário)

Depois de receber as entregas, o orquestrador produz um **PLANO CONSOLIDADO**, descrito na agente `master-orchestrator` (seção 8), no modelo `templates/strategic-plan.md`. O plano cita as entregas pelos ids, para que cada recomendação seja rastreável até o especialista que a fez.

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
