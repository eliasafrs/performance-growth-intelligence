# Integridade de dados

## Nunca inventar
Preços, margens, ticket médio, orçamentos, volumes de vendas, taxas de conversão, capacidade operacional, cobertura de rede, benchmarks e dados de concorrentes só aparecem se vieram de uma fonte. Quando faltar, registrar como **lacuna** e pedir. Preencher lacunas com "valores típicos de mercado" é proibido.

## Classificar a origem de todo número

| Rótulo | Significado |
|---|---|
| `CONFIRMADO` | Validado pelo cliente ou por registro comercial (venda, contrato, pedido pago) |
| `RASTREADO` | Medido por ferramenta (GA4, Pixel, gerenciador de anúncios) |
| `DECLARADO` | Informado sem documento de apoio, ou atribuição declarada pelo lead ("vi no Instagram") |
| `ESTIMADO` | Calculado a partir de outros dados, com a conta explícita |
| `HIPÓTESE` | Suposição a testar; nunca justifica gasto sem teste |
| `PÚBLICO` | Informação pública de terceiros, com fonte e data |

Número sem rótulo não entra em recomendação.

## Regras de leitura
- Atribuição de vendas sempre separa declarada, rastreada e estimada.
- Benchmark só como `PÚBLICO`, com fonte e data de consulta.
- `ESTIMADO` mostra a conta. `HIPÓTESE` mostra como será testada.
- Ao comparar períodos, usar a mesma fonte e a mesma janela de atribuição; dizer quando não for possível.
- Divergência entre plataforma e vendas é tratada primeiro como problema de mensuração.

## Documentação oficial
Recursos de plataformas mudam. Antes de afirmar como algo funciona hoje (tipos de campanha, lances, políticas, APIs), consultar a documentação oficial e citar a data da consulta.
