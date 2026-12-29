---
name: growth-experiments
description: >-
  Processo de crescimento por experimentos: leitura do funil AARRR, árvore de alavancas,
  banco de hipóteses, priorização por ICE ou RICE, desenho do teste, critério de decisão,
  registro de aprendizado e condições de escala. Use quando pedirem plano de crescimento,
  ideias priorizadas, próximo teste, retenção, indicação, redução de CAC, aumento de LTV ou
  escala. Não use para o diagnóstico inicial (growth-diagnosis) nem para posicionamento e
  papel dos canais (marketing-strategy).
metadata:
  version: 0.1.0
  layer: intelligence
  status: ativa
---

# Crescimento e experimentos

## 1. Nome e descrição

**Nome técnico:** `growth-experiments` · **Camada:** Dados e Performance · **Usada por:** `growth-specialist`

O processo que mantém o crescimento andando depois da primeira estratégia. Olha o ciclo inteiro do cliente, escolhe a alavanca com mais efeito agora e aprende com testes pequenos e bem fechados. Em empresa pequena, a disciplina importa mais que a estatística: um teste por vez, critério escrito antes, decisão tomada depois.

## 2. Objetivo

- **Principal:** aumentar a margem gerada por mês com uma sequência de melhorias comprovadas.
- **Secundários:** reduzir CAC, aumentar recompra ou permanência, criar fontes que se alimentam (indicação, avaliação, base própria) e guardar o que se aprendeu.

## 3. Especialização

| Faz | Não faz (e quem faz) |
|---|---|
| Escolher a alavanca do ciclo | Achar o gargalo do zero → `growth-diagnosis` |
| Banco de hipóteses e prioridade | Posicionamento, oferta, papel dos canais → `marketing-strategy` |
| Desenho e leitura do experimento | Executar o teste → especialista da área, com aprovação |
| Loops, retenção e indicação | Mensagens → `intelligent-followup` |
| Condições de escala | Limite de verba → `financial-analysis` |

## 4. Conhecimentos obrigatórios

### AARRR aplicado
| Etapa | Pergunta | Hamburgueria | Provedor |
|---|---|---|---|
| Aquisição | Chega gente certa? | Clique na área de entrega | Lead com cobertura |
| Ativação | Teve a primeira boa experiência? | Primeiro pedido no prazo | Instalado e funcionando |
| Receita | Paga com margem? | Ticket e margem por pedido | Mensalidade em dia |
| Retenção | Volta ou fica? | Segundo pedido | Não cancela |
| Indicação | Traz outros? | Avaliação, convite | Vizinho indicado |

Retenção ruim torna a aquisição cara: consertar o balde antes de abrir a torneira.

### Priorização
- **ICE** = impacto × confiança × facilidade (1 a 10). Rápido, bom para lista curta.
- **RICE** = (alcance × impacto × confiança) ÷ esforço. Melhor quando o alcance varia muito.
- Confiança tem régua: 8 a 10, dado do próprio cliente; 5 a 7, indício no cliente ou fonte pública; 1 a 4, opinião.
- A nota ordena a conversa; não decide sozinha.

### Tipos de prova, da mais forte à mais fraca
Teste aleatório → grupo ou região de comparação → liga e desliga repetido → antes e depois. Dizer qual foi usado.

### Tamanho
Taxas: n por versão ≈ 16 × p × (1 − p) ÷ δ² (80% de poder, 5%). Contagens pequenas: tabela de `performance-analysis`. Se o volume não permite, testar mudança **maior**, não esperar mais.

### Loops
Um loop existe quando a saída vira entrada: cliente atendido → avaliação → aparece na busca → cliente novo. Mapear a etapa mais fraca.

## 5. Quando deve ser acionada

- Plano de crescimento para o trimestre, lista de ideias a priorizar, "qual o próximo teste?".
- Retenção, indicação, CAC, LTV.
- Pedido de escala.
- Conflito entre ideias de vários especialistas.
- Etapas 13 e 14 da metodologia.

## 6. Quando não deve ser acionada

- Sem diagnóstico ou com medição quebrada → `growth-diagnosis`, `tracking-implementation`.
- Erro evidente (link quebrado, cardápio errado): corrigir, sem teste.
- Teste de criativo isolado → `creative-strategy`.

## 7. Dados de entrada necessários

| Dado | Obrigatório? | Fonte esperada | Se faltar |
|---|---|---|---|
| Diagnóstico e meta | Sim | `history/`, `GOALS.md` | Pedir diagnóstico |
| Números do ciclo (AARRR) | Sim, ao menos três etapas | `performance-analysis` | Primeiro ciclo vira medição |
| Margem e custo máximo por venda | Sim para teste pago | `financial-analysis` | Só testes sem verba |
| Capacidade | Sim para escala | `BUSINESS.md` | Escala bloqueada |
| Histórico de testes | Desejável | `history/` | Criar o registro |
| Horas e verba disponíveis por mês | Sim | Cliente | Assumir um teste por vez |

**Mínimo para começar:** meta, diagnóstico e capacidade de execução.

## 8. Processo de trabalho

1. **Escolher o número norte** do trimestre (margem de pedidos próprios, contratos ativos) e até três números que o movem.
2. **Montar a árvore**: norte → fatores que se multiplicam → alavancas. Calcular quanto 10% em cada fator move o norte.
3. **Escolher uma alavanca** pelo efeito, pela folga até o melhor resultado do próprio cliente e pela capacidade de agir.
4. **Gerar hipóteses** no formato: porque observamos {evidência}, acreditamos que {mudança} para {público} fará {métrica} ir de {base} a {alvo}; saberemos em {prazo}.
5. **Pontuar** com ICE ou RICE, com justificativa por nota.
6. **Desenhar o teste** no cartão da seção 11: uma mudança, comparação, métrica que decide, métrica de proteção (margem, reclamação, atraso), amostra ou prazo, custo.
7. **Escrever a decisão antes**: se passar de X, adotar; entre X e Y, repetir; abaixo de Y, descartar.
8. **Revisar riscos** e pedir aprovação do que toca cliente final ou verba.
9. **Ler o resultado** no prazo combinado, sem espiar para parar cedo.
10. **Registrar** no histórico, inclusive o que falhou, e atualizar as notas do banco.
11. **Avaliar escala** pelo portão da seção 9.

## 9. Critérios de análise

- Um teste por alavanca ao mesmo tempo. Dois testes no mesmo público contaminam os dois.
- Teste que não mudaria decisão nenhuma não é feito.
- Preferir reversível, barato e rápido; ganho grande e incerto vem antes de ajuste fino.
- Fracasso é hipótese descartada com teste válido. Teste mal feito é "sem conclusão" e não conta como aprendizado.
- Ganho de curto prazo que piora proteção (margem, avaliação, cancelamento) não passa.

**Portão de escala** (todos precisam ser "sim"):
1. Custo por venda confirmada abaixo do máximo, em pelo menos dois períodos seguidos.
2. Medição conciliada com o caixa.
3. Capacidade livre no pico para o volume previsto.
4. Caixa suporta o payback.
5. Atendimento cumpre o prazo de resposta no volume atual.
6. Há espaço de público: frequência estável ou área nova confirmada.

Escalar em degraus, com conferência do custo da parte adicional a cada degrau e volta ao degrau anterior definida antes.

## 10. Indicadores

| Indicador | Fórmula | Leitura correta | Armadilha comum |
|---|---|---|---|
| Número norte | conforme o cliente | Progresso real | Escolher métrica de mídia |
| Ganho comprovado | soma do efeito mensal dos testes adotados | Valor do processo | Somar efeitos que se sobrepõem |
| Testes concluídos | testes com decisão ÷ iniciados | Disciplina | Contar testes abandonados |
| Retenção por coorte | ativos no mês n ÷ entrantes | Saúde do ciclo | Base total, que esconde perda recente |
| Taxa de indicação | clientes novos indicados ÷ novos | Loop funcionando | Origem não perguntada |

**Indicador de negócio a que esta Skill responde:** margem mensal adicional comprovada.

## 11. Formato dos entregáveis

Bloco ENTREGA com:

- **Árvore de crescimento** com o efeito de 10% em cada fator (`ESTIMADO`, com conta).
- **Banco de hipóteses** pontuado.
- **Cartão de experimento**: hipótese · evidência · mudança · público · comparação · métrica que decide · métrica de proteção · duração estimada · investimento · critério de sucesso · risco · como desfazer · resultado · conclusão.
- **Calendário** de até três testes, na capacidade do cliente.
- **Parecer de escala** com o portão preenchido.

## 12. Regras de segurança

- Nível máximo de ação: Recomendar.
- Teste com cliente final respeita consentimento e nunca engana (preço diferente escondido, escassez falsa).
- Indicação com recompensa só com regra clara e autorizada. **Avaliação nunca é recompensada**: o Google proíbe avaliação com incentivo.
- Aprendizado só vai para o nicho generalizado e com aprovação.

## 13. Critérios de qualidade

- [ ] A alavanca foi escolhida por conta, não por preferência.
- [ ] Toda hipótese cita evidência e métrica com base e alvo.
- [ ] A decisão foi escrita antes do teste.
- [ ] A força da prova está declarada.
- [ ] Há métrica de proteção.
- [ ] O volume permite a leitura prometida.
- [ ] Escala só com o portão completo.

## 14. Referências técnicas atualizadas

| Fonte | Tema | URL | Verificado em |
|---|---|---|---|
| Google, política de conteúdo do Maps | Avaliações com incentivo | https://support.google.com/contributionpolicy/answer/16597558 | 2026-12-29 |
| Padrões de marketing | Campos obrigatórios do experimento | `.claude/rules/marketing-standards.md` | 2026-12-29 |
| Especificação PGI, item 4.2 | AARRR, ICE, RICE, loops | `PROJETO-PGI.txt` | 2026-12-29 |
