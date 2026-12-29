---
nicho: isp
nome: Provedor de internet (fibra óptica, FTTH)
versao: 0.1.0
status: ativa
atualizado_em: 2026-12-29
---

# Nicho: Provedor de internet (FTTH)

> Conhecimento genérico do segmento, sem dados de clientes. Não há benchmarks numéricos: nenhum foi documentado com fonte. **Ainda não validado por um operador do setor nem aplicado a um cliente.**
> Base: especificação PGI, itens 5.2 e 16.

## Arquivos
| Arquivo | Conteúdo |
|---|---|
| `NICHE.md` | Modelo de negócio, custos, operação, regulação, regras |
| `geographic-strategy.md` | Cobertura, viabilidade e prioridade de regiões |
| `audience.md` | Públicos, personas, jornada |
| `offers.md` | Planos, adicionais, instalação, permanência |
| `acquisition.md` | Meta Ads, Google, local e indicação |
| `sales-funnel.md` | Funil até a ativação, scripts, objeções |
| `followup.md` | As 12 situações, com mensagens |
| `kpis.md` | Indicadores |

## 1. Como o negócio ganha dinheiro
- Receita recorrente: mensalidade × tempo que o assinante fica. O lucro aparece depois que a mensalidade paga instalação, equipamento e venda.
- Rede é custo já feito: assinante novo em caixa com porta livre custa muito menos que assinante que exige obra.
- Receita adicional: plano superior, Wi-Fi extra, telefonia, streaming, câmeras, IP fixo, link dedicado.

## 2. Custos que afetam marketing
| Custo | Por que importa |
|---|---|
| Instalação (equipe, cabo, conectores) | Pago antes da primeira mensalidade; entra no payback |
| ONT e roteador em comodato | Capital parado; perda quando não é devolvido |
| Banda, transporte, manutenção | Custo mensal por assinante |
| Suporte e visita técnica | Sobe com instalação ruim e Wi-Fi mal dimensionado |
| Comissão de venda | Pagar por contrato ativado, não assinado, reduz venda ruim |
| Inadimplência e cobrança | Reduz a receita real |

## 3. Demanda
- Gatilhos: mudança de endereço, insatisfação com o atual, preço, trabalho ou estudo em casa, rede nova na rua.
- Cada região tem a própria história de concorrência e reputação. A média da cidade engana.

## 4. Particularidades operacionais
- **Viabilidade antes da promessa.** Rede na rua não garante porta livre na caixa.
- **Instalação limita a venda.** A agenda da equipe é o teto semanal.
- **Fila longa cancela contrato antes de nascer.**
- **Condomínio** depende de autorização e de infraestrutura interna.
- **Falha regional** muda o plano do dia: pausar anúncio e avisar o comercial.

## 5. Regulação que afeta oferta e venda
> Orientação para marketing, não parecer jurídico. Confirmar com o jurídico do provedor.

| Tema | O que a norma diz | Fonte |
|---|---|---|
| Oferta | Registro com código, prazo de vigência, preço, critério de reajuste; oferta não muda durante a vigência; repositório público com Etiqueta Padrão | RGC, arts. 21 a 23 |
| Permanência (fidelidade) | Até 12 meses para pessoa física, em troca de benefício; empresa pode ter prazo maior; sem renovação automática; oferecer alternativa sem vínculo | RGC, arts. 36 e 38 |
| Multa | Proporcional ao que falta e limitada ao benefício; não cabe quando a prestadora descumpre | RGC, art. 37 |
| Reajuste | Não antes de 12 meses da contratação | RGC, art. 39 |
| Aviso | 30 dias antes de fim de oferta, fim de permanência e reajuste | RGC, art. 31 |
| Porte | Até 5.000 acessos em serviço: regime reduzido (arts. 4º, 5º e 7º), segundo escritório especializado | Fonte secundária; conferir |
| Mudança automática ao fim da oferta | A regra do art. 31, § 2º foi anulada pelo Acórdão 389/2024, segundo a mesma fonte | Fonte secundária; conferir |
| Interrupção | Crédito proporcional por interrupção acima de 10 minutos, válido também para pequenos | Anatel |
| Telemarketing | Não Me Perturbe passou a valer para todas as operadoras, inclusive pequenas, segundo a imprensa | Fonte secundária; conferir |
| Consumidor | Oferta vincula; venda casada proibida; 7 dias de arrependimento fora do estabelecimento | CDC, arts. 30, 39 e 49 |

Na dúvida sobre porte, planejar pela regra mais exigente: oferta clara é também melhor venda.

## 6. Objetivos comerciais típicos (especificação)
Gerar contratos, aumentar penetração onde há rede, reduzir CAC, melhorar conversão, aumentar ticket, vender adicionais e combos, melhorar retenção, identificar regiões de maior potencial.

## 7. Regras do nicho
- **Lead não é contrato, e contrato não é cliente.** O resultado é contrato ativado e receita.
- Nunca anunciar disponibilidade sem cobertura confirmada.
- Nunca escalar acima da capacidade de instalação e atendimento.
- Internet avulsa sempre disponível quando houver combo.
- Dizer a diferença entre velocidade por cabo e por Wi-Fi.

## A validar com um operador
- Nomes de etapas e status usados no ERP.
- Tempo típico entre contrato e instalação, e o que o alonga.
- Motivos reais de cancelamento nos primeiros 90 dias.
- Práticas de comissão e de retirada de equipamento.

## Fontes
| Fonte | Tema | URL | Consultado em |
|---|---|---|---|
| Especificação PGI, itens 5.2 e 16 | Nicho e piloto B | `PROJETO-PGI.txt` | 2026-12-29 |
| Anatel, Resolução 765/2023 | RGC e vigência (01/09/2025) | https://informacoes.anatel.gov.br/legislacao/resolucoes/2023/1900-resolucao-765 | 2026-12-29 |
| LegisWeb | Texto dos arts. 21 a 23, 31, 36 a 39 | https://www.legisweb.com.br/legislacao/?id=451747 | 2026-12-29 |
| SCM Jurídico (secundária) | Regime por porte | https://www.scm.adv.br/guias/novo-rgc-para-provedores | 2026-12-29 |
| SCM Jurídico (secundária) | Porte e anulação do art. 31, § 2º | https://www.scm.adv.br/blog/contratos-para-provedores/novo-rgc-anatel-contratos-provedores | 2026-12-29 |
| Anatel | Interrupção, qualidade, pequeno porte | https://www.gov.br/anatel/pt-br/dados/qualidade/qualidade-dos-servicos/duvidas-frequentes/ | 2026-12-29 |
| Jornal Opção (secundária) | Não Me Perturbe para todas as operadoras | https://www.jornalopcao.com.br/ultimas-noticias/nao-me-perturbe-e-fim-do-prefixo-0303-anatel-altera-regras-do-telemarketing-745126/ | 2026-12-29 |
| Planalto | CDC | https://www.planalto.gov.br/CCIVIL_03/leis/L8078compilado.htm | 2026-12-29 |
