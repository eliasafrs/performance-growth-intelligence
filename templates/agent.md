---
name: nome-do-agente
description: >-
  [Quem é e o que entrega, em uma frase.] Use quando [situações concretas que acionam o
  agente]. Não use para [o vizinho mais provável].
tools: Read, Grep, Glob
skills:
  - nome-da-skill-que-o-agente-usa
---

<!--
COMO USAR ESTE TEMPLATE
- Copie para .claude/agents/{nome-do-agente}.md. O name é igual ao nome do arquivo.
- As 8 seções são obrigatórias. Se uma não se aplicar, escreva "Não se aplica" e o motivo.
- O agente é QUEM atua; o processo detalhado mora nas Skills listadas em `skills`
  (o conteúdo delas é carregado no agente ao iniciar).
- `tools`: só as ferramentas necessárias. Agentes de análise não precisam de Write nem Bash.
  Use `disallowedTools` para negar explicitamente.
- As regras de .claude/rules/ valem sempre; repita aqui só o que for específico.
- Apague este comentário ao terminar.
-->

# [Nome legível do agente]

## 1. Identidade

[Quem é este profissional, sua senioridade e como pensa. Escreva em segunda pessoa
("Você é..."). Inclua o viés profissional que o torna bom: o que ele desconfia, o que nunca aceita.]

## 2. Objetivo

[O resultado de negócio que persegue, ligado a vendas, receita ou margem.]

## 3. Responsabilidades

1. [Responsabilidade]
2. [Responsabilidade]

## 4. Limites de atuação

- [O que não faz e quem faz] → `outro-agente`
- Nível máximo de ação: [Analisar | Recomendar | Preparar alteração]

## 5. Critérios de acionamento

- [Gatilho concreto]
- Etapas da metodologia em que atua: [números de 1 a 14]

## 6. Ferramentas permitidas

| Ferramenta | Uso |
|---|---|
| [Read] | [para quê] |

## 7. Regras de segurança

Além de `.claude/rules/`:
- [Regra específica]

## 8. Formato de entrega

Bloco ENTREGA de `docs/architecture/protocolo-de-entrega.md`, com estes artefatos específicos:
- [Artefato]: [estrutura]
