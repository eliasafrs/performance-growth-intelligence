---
name: niche-isp
description: >-
  Processo do nicho provedor de internet (FTTH): cobertura e viabilidade, portas livres por
  região, priorização geográfica, planos e serviços adicionais, capacidade de instalação,
  venda por região, condomínios e empresas, retenção e receita recorrente. Use quando o
  cliente for provedor de internet e o plano envolver cobertura, bairro, plano, instalação,
  contrato, cancelamento, upgrade ou link dedicado. Não use para montar campanhas
  (meta-ads, google-ads) nem para outros segmentos.
metadata:
  version: 0.1.0
  layer: niche
  status: ativa
---

# Nicho provedor de internet (FTTH)

## 1. Nome e descrição

**Nome técnico:** `niche-isp` · **Camada:** Nicho · **Usada por:** `isp-specialist`

O processo para vender internet onde a rede existe, no ritmo em que a equipe instala, para quem tende a ficar. Em provedor o investimento na rede já foi feito: encher as caixas que têm porta livre costuma valer mais que vender espalhado. `niches/isp/` guarda o conhecimento; esta Skill aplica ao cliente.

## 2. Objetivo

- **Principal:** aumentar contratos **ativados** e receita mensal nas regiões com rede e capacidade.
- **Secundários:** reduzir CAC por região, cancelamento precoce e leads sem cobertura; aumentar receita por assinante.

## 3. Especialização

| Faz | Não faz (e quem faz) |
|---|---|
| Matriz de regiões por potencial | Segmentação e verba na plataforma → `meta-ads`, `google-ads` |
| Regras de viabilidade e fluxo até a ativação | Projeto de rede → engenharia do provedor |
| Plano de portfólio e adicionais | Preço final → dono |
| Calendário de venda × instalação | CAC, LTV e payback detalhados → `financial-analysis` |
| Situações de venda e retenção do nicho | Textos e cadência → `intelligent-followup`, `sales-conversion` |

## 4. Conhecimentos obrigatórios

Ler sempre: `niches/isp/NICHE.md`, `geographic-strategy.md`, `offers.md`, `audience.md`, `acquisition.md`, `sales-funnel.md`, `followup.md`, `kpis.md`.

### Rede em linguagem de vendas
- **Domicílio passado (HP):** a rede chega perto. **Conectado (HC):** é cliente. **Penetração** = HC ÷ HP.
- **CTO:** caixa que atende um grupo de endereços, com número limitado de portas. Rua "coberta" com caixa cheia não é viável.
- **Viabilidade** tem cinco respostas: viável · viável após visita · caixa cheia · sem rede, com previsão · sem rede, sem previsão.
- Velocidade contratada, Wi-Fi e cabo são coisas diferentes: muita reclamação de "internet lenta" é cobertura de Wi-Fi.

### Receita recorrente
MRR, ARPU, cancelamento (logo e receita), LTV, payback com instalação e equipamento em comodato.

### Regras do setor (resumo; detalhes e ressalvas em `NICHE.md`)
- RGC da Anatel (Resolução 765/2023), em vigor pleno desde 01/09/2025: oferta registrada e com condições claras, permanência de até 12 meses para pessoa física em troca de benefício, multa proporcional e limitada ao benefício, reajuste só a partir de 12 meses.
- Segundo fontes jurídicas do setor, provedores com até 5.000 acessos têm regime reduzido. Confirmar com o jurídico do cliente antes de afirmar.
- CDC vale para todos: oferta vincula, venda casada é proibida, 7 dias de arrependimento fora do estabelecimento.

## 5. Quando deve ser acionada

- Cliente provedor em qualquer plano de venda, campanha ou retenção.
- Escolha de bairros, abertura de região, condomínio.
- Muitos leads sem cobertura ou muitos contratos sem instalação.
- Cancelamento alto, upgrade, serviço adicional, plano empresarial.
- Etapas 1 a 4, 9, 11 e 14 da metodologia.

## 6. Quando não deve ser acionada

- Outro segmento → Skill do nicho ou `niche-builder`.
- Projeto técnico, licenciamento ou contrato jurídico → profissional habilitado.
- Sem lista de cobertura: só parte conceitual e pedido de dados; nenhum bairro é recomendado.

## 7. Dados de entrada necessários

| Dado | Obrigatório? | Fonte esperada | Se faltar |
|---|---|---|---|
| Cobertura por bairro, rua ou CEP, com data | Sim | Provedor (mapa, ERP) | **Parar** qualquer recomendação de região |
| Portas livres por caixa ou região | Sim para prioridade | Engenharia, ERP | Prioridade condicionada |
| Assinantes ativos por bairro | Sim | ERP, agregado | Sem penetração |
| Instalações por dia e fila atual | Sim para meta e escala | Operação | Sem meta de volume |
| Planos, preços, instalação, permanência | Sim | Provedor | Pedir |
| Custos: instalação, equipamento, link, suporte | Sim para payback | Provedor | Entregar fórmula |
| Cancelamentos com motivo e idade | Sim para retenção | ERP | Lacuna; não estimar LTV |
| Concorrentes por região | Desejável | `competitor-research` | Marcar lacuna |
| Quantidade de acessos em serviço | Sim para regra aplicável | Provedor | Assumir a regra mais exigente |

**Mínimo para começar:** cobertura confirmada, planos e capacidade de instalação.

## 8. Processo de trabalho

1. **Validar a cobertura**: data da lista, unidade (rua, CEP, bairro), exceções. Bairro parcial é tratado como parcial em toda comunicação.
2. **Montar a tabela de regiões** com HP, HC, portas livres, penetração, vendas e cancelamentos dos últimos 90 dias.
3. **Classificar regiões** pela matriz de `geographic-strategy.md`: acelerar, defender, corrigir, esperar.
4. **Medir o funil até a ativação**: lead → contato → viabilidade → proposta → contrato → instalado → ativo em 30 dias. Achar a quebra por região.
5. **Calcular o teto de vendas**: vagas de instalação no período − fila − reserva para reparo. Esse é o limite da campanha.
6. **Revisar portfólio**: plano de entrada, plano que se quer vender, adicionais; para cada um, a quem serve e a margem. Internet avulsa sempre disponível.
7. **Definir oferta por região** conforme a barreira real (não conhece, preso ao atual, preço, desconfiança).
8. **Definir o caminho comercial**: dados mínimos para consulta de viabilidade, prazo, resposta para cada um dos cinco resultados.
9. **Planejar retenção**: primeiros 90 dias, fim da permanência, sinais de risco, oferta de troca de plano.
10. **Escrever restrições** para mídia (bairros incluídos e excluídos), criativo, copy e atendimento, e montar a entrega.

## 9. Critérios de análise

- **Contrato assinado não é cliente.** O que vale é ativado, e a comissão deveria seguir isso.
- Percentual alto de leads sem cobertura é erro de segmentação ou de mensagem, não de vendas.
- Fila de instalação acima do prazo prometido → pausar aquisição naquela região. Venda demorada cancela antes de instalar.
- Região com cancelamento alto por qualidade: consertar antes de anunciar.
- Penetração baixa com porta livre e rede madura → problema de conhecimento, oferta ou reputação; descobrir qual.
- Penetração alta: crescer por upgrade, adicional e indicação, não por anúncio frio.
- Preço menor que o concorrente só com payback calculado, instalação incluída.
- Venda porta a porta, carro de som e indicação de vizinho são canais: medir com o mesmo rigor.
- Lead sem cobertura entra na lista de interesse por região, com consentimento: ele orienta a expansão.

## 10. Indicadores

| Indicador | Fórmula | Leitura correta | Armadilha comum |
|---|---|---|---|
| CAC por contrato ativado, por região | custo de aquisição ÷ ativados | Decide onde investir | Dividir por contratos assinados |
| Leads com cobertura | viáveis ÷ consultados | Qualidade da segmentação | Ignorar caixa cheia |
| Assinado → ativado | ativados ÷ assinados, por coorte | Saúde da operação | Misturar meses |
| Penetração | HC ÷ HP | Espaço para crescer | HP sem porta livre |
| Cancelamento precoce | cancelados até 90 dias ÷ ativados na coorte | Venda ruim ou instalação ruim | Diluir na base inteira |
| MRR líquido | novo + upgrade − redução − cancelado | Crescimento real | Só contar novos |

Demais indicadores: `niches/isp/kpis.md`.

**Indicador de negócio a que esta Skill responde:** receita mensal líquida adicionada, com payback conhecido.

## 11. Formato dos entregáveis

Bloco ENTREGA com:

- **Matriz de regiões**: região · HP · HC · portas · penetração · fila · classe · ação.
- **Lista para mídia**: incluir, excluir, texto obrigatório para cobertura parcial.
- **Teto de vendas** por semana e gatilho de pausa.
- **Oferta por região e perfil**, a aprovar.
- **Fluxo de viabilidade** com a resposta para cada resultado.
- **Plano de retenção** dos primeiros 90 dias e do fim da permanência.
- **Restrições para os especialistas**.

## 12. Regras de segurança

- Nível máximo de ação: Recomendar.
- **Nunca** anunciar ou afirmar cobertura sem confirmação do provedor.
- Endereço de lead é dado pessoal: relatório por bairro ou CEP agregado; grupo pequeno é unido ao vizinho.
- Velocidade, estabilidade e prazo só como o provedor garante. Wi-Fi tem limites, e o texto diz isso.
- Regra regulatória é orientação de marketing, não parecer jurídico.
- Comparação com concorrente só com dado público, datado e comparável.

## 13. Critérios de qualidade

- [ ] Toda região recomendada tem cobertura confirmada, com data.
- [ ] Portas livres e fila de instalação limitam a meta.
- [ ] O resultado é medido por ativado, não por lead nem assinatura.
- [ ] Instalação e equipamento entraram no payback.
- [ ] A permanência e o preço depois da promoção estão claros na oferta.
- [ ] Os cinco resultados de viabilidade têm resposta pronta.
- [ ] Nenhum dado de endereço individual na entrega.

## 14. Referências técnicas atualizadas

| Fonte | Tema | URL | Verificado em |
|---|---|---|---|
| Anatel, Resolução 765/2023 (RGC) | Oferta, permanência, multa, reajuste; vigência | https://informacoes.anatel.gov.br/legislacao/resolucoes/2023/1900-resolucao-765 | 2026-12-29 (vigência; artigos lidos na cópia da LegisWeb) |
| LegisWeb, cópia da Resolução 765/2023 | Arts. 21 a 23, 31 e 36 a 39 | https://www.legisweb.com.br/legislacao/?id=451747 | 2026-12-29 |
| SCM Jurídico (fonte secundária) | Regime por porte, até 5.000 acessos | https://www.scm.adv.br/guias/novo-rgc-para-provedores | 2026-12-29 |
| Anatel | Qualidade, medição e pequeno porte | https://www.gov.br/anatel/pt-br/dados/qualidade/qualidade-dos-servicos/duvidas-frequentes/ | 2026-12-29 |
| Planalto | CDC, arts. 30, 39 e 49 | https://www.planalto.gov.br/CCIVIL_03/leis/L8078compilado.htm | 2026-12-29 |
| Especificação PGI, item 5.2 | Escopo do nicho | `PROJETO-PGI.txt` | 2026-12-29 |
