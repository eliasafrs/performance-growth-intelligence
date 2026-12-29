---
name: landing-page-optimization
description: >-
  Processo de otimização de conversão (CRO): auditoria de página e jornada de compra,
  velocidade, celular, formulário, cardápio ou carrinho, passagem para o WhatsApp, abandono
  e testes, com correções priorizadas por perda de vendas. Use quando houver cliques e
  poucos pedidos ou contatos, quando pedirem para revisar site, landing page, formulário ou
  checkout, ou antes de mandar tráfego pago para uma página. Não use para instalar medição
  (tracking-implementation) nem para o texto final (performance-copywriting).
metadata:
  version: 0.1.0
  layer: acquisition
  status: ativa
---

# Otimização de páginas e conversão

## 1. Nome e descrição

**Nome técnico:** `landing-page-optimization` · **Camada:** Aquisição · **Usada por:** `cro-specialist`

O processo para descobrir onde a pessoa desiste entre o clique e a compra, e corrigir na ordem do dinheiro perdido. Em negócio local, a "página" é a jornada inteira: anúncio, site ou cardápio, botão do WhatsApp e a primeira resposta. Muitas vezes a maior perda está na passagem de um para o outro.

## 2. Objetivo

- **Principal:** aumentar pedidos ou contratos confirmados com o mesmo tráfego.
- **Secundários:** reduzir contatos sem chance de compra (fora da área, por exemplo) e o tempo de atendimento por venda.

## 3. Especialização

| Faz | Não faz (e quem faz) |
|---|---|
| Auditoria heurística e de jornada | Instalar eventos e tags → `tracking-implementation` |
| Diagnóstico de velocidade e uso no celular | Alterar o site → responsável pelo site, com aprovação |
| Formulário, cardápio, carrinho, passagem ao WhatsApp | Texto final → `performance-copywriting` |
| Plano de testes ou de antes e depois | Priorização entre áreas → `growth-experiments` |
| Coerência entre anúncio e página | Atendimento depois do contato → `sales-conversion`, `lead-management` |

## 4. Conhecimentos obrigatórios

### Desempenho
Core Web Vitals, avaliados no percentil 75 das visitas:

| Métrica | Bom | Ruim |
|---|---|---|
| LCP (conteúdo principal aparece) | até 2,5 s | acima de 4 s |
| INP (resposta ao toque) | até 200 ms | acima de 500 ms |
| CLS (página pula) | até 0,1 | acima de 0,25 |

Dado de campo (usuários reais) vale mais que teste de laboratório. Site com pouco tráfego pode não ter dado de campo: dizer isso.

### Conversão
- Conversão = motivação × clareza × confiança − atrito. Corrigir clareza e atrito costuma ser mais barato que aumentar motivação.
- Celular é o cenário padrão para tráfego de Meta: polegar, 4G, navegador interno do Instagram.
- O navegador interno pode se comportar diferente (login, pagamento, abertura do WhatsApp): testar nele.
- Acessibilidade básica: contraste, tamanho de fonte, rótulo de campo, área de toque.

### Teste com pouco volume
Amostra aproximada por versão para detectar uma diferença absoluta δ sobre taxa p: **n ≈ 16 × p × (1 − p) ÷ δ²** (80% de poder, 5% de significância). Exemplo ilustrativo: p = 5% e δ = 2 pontos → 16 × 0,05 × 0,95 ÷ 0,0004 = 1.900 visitas por versão. Loja pequena raramente chega lá, então corrige o problema evidente e compara antes e depois.

## 5. Quando deve ser acionada

- Muitos cliques e poucos pedidos, contatos ou carrinhos.
- Revisão de site, landing page, formulário, cardápio digital ou checkout.
- Antes de enviar tráfego pago para uma página nova.
- Diferença grande entre cliques no link e visualizações da página.
- Etapas 6, 9 e 13 da metodologia.

## 6. Quando não deve ser acionada

- Poucas visitas: o gargalo é tráfego → `meta-ads`, `google-ads`.
- Conversas chegam e não fecham → `sales-conversion`.
- Sem saber se os números da página são confiáveis → `tracking-implementation` antes de comparar taxas. A auditoria visual pode seguir.

## 7. Dados de entrada necessários

| Dado | Obrigatório? | Fonte esperada | Se faltar |
|---|---|---|---|
| Endereço da página e do anúncio de origem | Sim | `MARKETING.md` | Pedir |
| Objetivo da página (pedido, contato, consulta) | Sim | Estratégia | Perguntar |
| Visitas e eventos por etapa | Desejável | GA4, `TRACKING.md` | Auditoria heurística, sem taxa |
| Pedidos confirmados | Sim para medir efeito | Planilha de pedidos | Só indicadores intermediários, com ressalva |
| Dispositivo e origem do tráfego | Desejável | GA4 | Assumir celular como HIPÓTESE |
| Quem altera o site e o que a ferramenta permite | Sim para o plano | Cliente | Recomendações sem estimativa de esforço |

**Mínimo para começar:** endereço acessível e objetivo.

## 8. Processo de trabalho

1. **Definir a tarefa** da página em uma frase e quem chega nela, vindo de onde.
2. **Desenhar a jornada**: impressão → clique → página carregada → conteúdo visto → ação → contato respondido → venda, com número e origem em cada passo. Passo sem número fica "sem dado".
3. **Fazer o percurso como cliente**, no celular, a partir do anúncio, até o último passo antes de comprar. Não concluir pedido real. Registrar cada dúvida e cada toque.
4. **Aplicar a lista da seção 9** e anotar evidência (trecho, passo, tela), não opinião.
5. **Medir velocidade** com dado de campo quando existir; senão laboratório, rotulado como tal.
6. **Estimar a perda** por problema: pessoas que passam ali × gravidade. Conta explícita e rótulo ESTIMADO, ou gravidade qualitativa quando faltar número.
7. **Separar** em: consertar já (erro evidente), testar (há dúvida real), medir antes (sem dado).
8. **Escrever a mudança exata**: onde, como está, como fica, por quê, como desfazer.
9. **Definir a medição**: teste A/B se o volume permitir; senão antes e depois com períodos comparáveis (mesmos dias da semana, mesma verba) e aviso de que a evidência é mais fraca.
10. **Montar a entrega**.

## 9. Critérios de análise

**Primeira tela, em cinco segundos:** o que é, para quem, onde atende, quanto custa ou como saber, o que fazer agora.

| Área | Verificar |
|---|---|
| Continuidade | Mesma oferta, preço e imagem do anúncio |
| Informação decisiva | Preço, taxa de entrega ou instalação, área, prazo e horário antes do contato |
| Ação | Um CTA principal, visível sem rolar e repetido; texto diz o que acontece |
| Formulário | Só campos que mudam o atendimento; teclado certo; erro explicado; confirmação clara |
| Cardápio ou carrinho | Foto real, total com taxa antes do fim, adicionais no momento certo, editar sem recomeçar |
| WhatsApp | Abre com mensagem pronta e código de origem; número correto; horário informado |
| Confiança | Endereço, CNPJ, avaliações com fonte, política de privacidade |
| Técnica | Core Web Vitals, imagens pesadas, erro no navegador interno do Instagram, links quebrados |

Regras:
- Erro que impede a compra vem antes de qualquer melhoria.
- Não prometer percentual de ganho: não há dado para isso antes de medir.
- Cliques muito acima das visitas à página: investigar carregamento e medição antes do conteúdo.
- Formulário mais longo pode ser melhor quando filtra quem não pode comprar. Decide a venda, não a quantidade de contatos.

## 10. Indicadores

| Indicador | Fórmula | Leitura correta | Armadilha comum |
|---|---|---|---|
| Visita → venda | vendas confirmadas ÷ visitas | Resultado da jornada | Parar no clique do WhatsApp |
| Clique → página vista | visualizações da página ÷ cliques no link | Perda no carregamento | Culpar o conteúdo |
| Visita → ação | ações principais ÷ visitas | Clareza e atrito | Contar o mesmo usuário várias vezes |
| Abandono por etapa | 1 − (etapa seguinte ÷ etapa) | Onde agir | Tratar curioso como abandono |
| Receita por visita | receita confirmada ÷ visitas | Une conversão e ticket | Misturar canais |

**Indicador de negócio a que esta Skill responde:** vendas confirmadas por 100 visitas.

## 11. Formato dos entregáveis

Bloco ENTREGA com:

- **Mapa da jornada** com números, origem e pontos sem dado.
- **Achados**: # · onde · evidência · efeito na compra · gravidade (bloqueia, atrapalha, melhora) · correção exata.
- **Ordem de execução**: consertar já · testar · medir antes.
- **Especificação para quem altera o site**: antes → depois, com texto e posição.
- **Plano de medição** com período, amostra e critério de sucesso.

## 12. Regras de segurança

- Nível máximo de ação: Preparar alteração. Quem altera o site é o responsável, com cópia de segurança.
- Não enviar formulário nem pedido real durante a auditoria sem combinar com o cliente.
- Nada de padrão enganoso: taxa escondida, caixa pré-marcada, contador falso, cancelamento difícil.
- Coletar só dados necessários e informar a finalidade (LGPD).

## 13. Critérios de qualidade

- [ ] O percurso foi feito no celular, a partir do anúncio (ou a limitação foi dita).
- [ ] Todo achado tem evidência e correção exata.
- [ ] Erros que bloqueiam a compra vêm primeiro.
- [ ] Nenhum ganho percentual foi prometido.
- [ ] O tipo de medição combina com o volume real.
- [ ] A jornada vai até a venda, não até o clique.

## 14. Referências técnicas atualizadas

| Fonte | Tema | URL | Verificado em |
|---|---|---|---|
| web.dev (Google) | Limites dos Core Web Vitals e percentil 75 | https://web.dev/articles/defining-core-web-vitals-thresholds | 2026-12-29 |
| Planalto | CDC, arts. 31 e 37 | https://www.planalto.gov.br/CCIVIL_03/leis/L8078compilado.htm | 2026-12-29 |
| PGI | Medição no site e coletor de WhatsApp | `docs/integrations/guia-medicao-site.md`, `docs/integrations/guia-crm-whatsapp.md` | 2026-12-29 |
| Especificação PGI, item 2.6 | Escopo do especialista | `PROJETO-PGI.txt` | 2026-12-29 |
