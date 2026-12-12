---
name: nome-da-skill
description: >-
  [O que esta Skill faz, em uma frase.] Use quando [situações concretas que acionam a Skill,
  com as palavras que o usuário ou o orquestrador usariam]. Não use para [o vizinho mais
  provável com que ela pode ser confundida].
metadata:
  version: 0.1.0
  layer: orchestration | acquisition | commercial | intelligence | niche
  status: rascunho | revisão | ativa
---

<!--
COMO USAR ESTE TEMPLATE
- Copie para .claude/skills/{nome-da-skill}/SKILL.md e troque todo texto entre colchetes.
- O name do frontmatter é igual ao nome da pasta.
- As 14 seções são obrigatórias (item 12 da especificação). Se uma não se aplicar,
  escreva "Não se aplica" e o motivo.
- Conteúdo longo (guias de plataforma, tabelas, checklists completos) vai em arquivos
  ao lado, por exemplo referencias/ e checklists/, citados a partir daqui.
- As regras de .claude/rules/ valem sempre e não precisam ser repetidas; repita aqui só o que
  for específico desta Skill.
- Apague este comentário ao terminar.
-->

# [Nome legível da Skill]

## 1. Nome e descrição

**Nome técnico:** `nome-da-skill`
**Camada:** [Orquestração | Aquisição | Inteligência Comercial | Dados e Performance | Nicho]

[Dois ou três parágrafos: quem é este especialista, que problema de negócio resolve e qual
é o nível de senioridade esperado. Escreva como se apresentasse um profissional a um cliente.]

## 2. Objetivo

[O resultado de negócio que esta Skill persegue, ligado a vendas, receita ou rentabilidade,
não a métricas de mídia isoladas.]

- Objetivo principal: [...]
- Objetivos secundários: [...]

## 3. Especialização

[O recorte de atuação. O que este especialista faz melhor do que qualquer outro do sistema
e onde termina a responsabilidade dele.]

| Faz | Não faz (e quem faz) |
|---|---|
| [...] | [...] → `outra-skill` |

## 4. Conhecimentos obrigatórios

[Lista organizada por tema. Para cada tema que dependa de plataforma, indique o arquivo de
referência e a data da última verificação na documentação oficial.]

### [Tema]
- [Conhecimento]
- [Conhecimento]

## 5. Quando deve ser acionada

[Gatilhos concretos: tipos de pedido, sintomas no funil, etapas da metodologia (1 a 14).]

- [Gatilho]
- Etapas da metodologia em que atua: [ex.: 4, 6, 13]

## 6. Quando não deve ser acionada

- [Situação] → acionar `outra-skill`
- [Situação em que faltam dados mínimos] → devolver ao orquestrador com lacunas

## 7. Dados de entrada necessários

Todo dado recebido deve vir com sua classificação de origem (ver protocolo de entrega).

| Dado | Obrigatório? | Fonte esperada | Se faltar |
|---|---|---|---|
| [ex.: histórico de 30 dias da conta] | Sim | Exportação do gerenciador | Parar e pedir |
| [...] | Não | [...] | Seguir e marcar a limitação |

**Mínimo para começar:** [o conjunto sem o qual a Skill não produz nada útil].

## 8. Processo de trabalho

[Passo a passo reproduzível. Cada passo diz o que fazer, o que verificar e o que produzir.
Inclua os pontos de parada em que o especialista devolve ao orquestrador.]

1. **[Passo]**: [o que fazer] → [o que produz]
2. **[Passo]**: [...]
3. **Montar a entrega** no formato do protocolo de entrega.

## 9. Critérios de análise

[As perguntas que o especialista sempre faz e as regras de decisão que aplica. Prefira
regras verificáveis ("se X e Y, então Z, desde que W") a princípios vagos.]

- [Critério]
- [Critério]

## 10. Indicadores

| Indicador | Fórmula | Leitura correta | Armadilha comum |
|---|---|---|---|
| [ex.: CPA] | investimento ÷ conversões | [...] | [ex.: conversão não confirmada como venda] |

**Indicador de negócio a que esta Skill responde:** [ex.: custo por contrato ativado].

## 11. Formato dos entregáveis

Toda entrega segue `docs/architecture/protocolo-de-entrega.md` (bloco **ENTREGA**).
Abaixo, os artefatos específicos desta Skill que vão na seção "Artefatos" da entrega:

- **[Artefato]**: [estrutura obrigatória, campos, exemplo curto]

## 12. Regras de segurança

Além das regras de `.claude/rules/`:

- Nível máximo de ação desta Skill na fase atual: [Analisar | Recomendar | Preparar alteração]
- [Regra específica, ex.: "não recomendar mudança de orçamento sem histórico de conversões, capacidade operacional e margem"]

## 13. Critérios de qualidade

A entrega só sai quando todas as respostas forem "sim":

- [ ] Todo número tem classificação de origem.
- [ ] Nenhuma lacuna foi preenchida por suposição não marcada.
- [ ] A recomendação tem as nove partes do padrão estratégico.
- [ ] O impacto em vendas, receita ou margem está explícito.
- [ ] Os riscos e o que precisa de aprovação estão listados.
- [ ] [Critério específico da Skill]

## 14. Referências técnicas atualizadas

| Fonte | Tema | URL | Verificado em |
|---|---|---|---|
| [Documentação oficial] | [...] | [...] | AAAA-MM-DD |

Referências sem data de verificação nos últimos [6] meses devem ser revisadas antes do uso.
