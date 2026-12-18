# Rastreamento — Entre Irmãos Burguers

| Item | Situação | Origem | Observações |
|---|---|---|---|
| Padrão de UTMs | PENDENTE | — | Padrão proposto na rodada 0 (`history/2026-12-12-homologacao/99-plano-consolidado.md`, análise preliminar sem especialista ativo) |
| Pixel da Meta / eventos | PENDENTE | — | Código do site não lido. Já há R$ 450/mês no Meta (DECLARADO, dono via Eliasaf, 2026-12-12), sem saber o que é medido |
| Conversions API | PENDENTE | — | O pedido fecha no WhatsApp: a venda só vira evento se alguém registrar o pedido confirmado |
| Conversões Google Ads | PENDENTE | — | Já há R$ 150/mês no Google (DECLARADO, dono via Eliasaf, 2026-12-12) |
| GA4: eventos-chave | PENDENTE | — | |
| Registro de pedidos com valor (caixa/PDV) | Provavelmente não existe: o dono não tem ticket médio ("ainda não tenho pois a hamburgueria é recente") | HIPÓTESE | Leitura da resposta 3 (dono, via Eliasaf, 2026-12-12) |
| Ligação lead → venda | PROPOSTO | — | Código de origem nos links de WhatsApp + coletor no cPanel + `vendas-por-origem` (ADR 0006, etapa 1 escolhida pelo Eliasaf em 2026-12-18; falta instalar) |
| Origem declarada pelo cliente ("como nos conheceu") | PENDENTE | — | |
| Consentimento de cookies | PENDENTE | — | |
| Contagem por canal | Só aproximada: balcão "a maior parte", WhatsApp "uns 30" (provavelmente por mês, `HIPÓTESE`), iFood no 1º mês | DECLARADO | Resposta 2 (dono, via Eliasaf, 2026-12-12) |

## Contas e conectores (ADR 0005)

Só IDs que não são segredo. Credenciais ficam no `.env` local com o prefixo `ENTRE_IRMAOS_`.

| Plataforma | Conta / ID | Conector | Situação | Origem |
|---|---|---|---|---|
| Meta Ads | Conta de anúncios 942141925372417, portfólio "Entre Irmãos Burguer" (pré-paga; verificação do negócio pendente) | `meta_ads` | Não conectado (Etapa 2) | DECLARADO · Eliasaf · 2026-12-12 |
| Google Ads | Conta Google do negócio informada pelo Eliasaf; ID da conta PENDENTE | `google_ads` | Não conectado (Etapa 2) | DECLARADO · Eliasaf · 2026-12-17 |
| GA4 | PENDENTE (criar na Etapa 3) | `google_analytics` | — | — |
| Tag Manager | PENDENTE (criar na Etapa 3) | — | — | — |
| Pixel / conjunto de dados | PENDENTE (criar na Etapa 3) | — | — | — |
| Site | Lovable + cPanel; Tag Manager entra pelo Lovable (`docs/integrations/guia-medicao-site.md`) | — | — | DECLARADO · Eliasaf · 2026-12-17 |
| Pedidos confirmados | `data/imports/entre-irmaos/pedidos-confirmados.csv` (modelo em `templates/`) | `integrations/pgi_integrations.py` | Planilha ainda não adotada | — |
| Coletor de cliques WhatsApp | `wa.php` no cPanel; CSVs em `pgi-dados/` fora de `public_html`, baixados para `data/imports/entre-irmaos/cliques/` | `vendas-por-origem`, `google-conversoes` | Não instalado (ADR 0006) | — |

## Confiabilidade da mensuração
**Não confiável** · 2026-12-12 (rodada 1). Não há ticket médio nem número de pedidos por canal. Os números disponíveis são declarações aproximadas. R$ 600/mês em mídia (`DECLARADO`) rodam sem nenhuma medição conhecida de pedido confirmado. Nenhum custo por pedido pode ser medido até haver registro de pedido com canal, valor e origem.
