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

<!-- Modelo de ENTREGA de especialista. Regras e significado de cada campo: docs/architecture/protocolo-de-entrega.md (seção 3). -->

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
