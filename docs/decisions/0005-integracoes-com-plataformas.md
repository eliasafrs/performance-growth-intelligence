# ADR 0005 — Integração com Meta e Google: leitura primeiro, pelos conectores oficiais

- **Status:** aceito · **Data:** 2026-12-17 · **Decidido por:** Eliasaf
- **Substitui:** o item 4 ("APIs externas: não integrar inicialmente") do [ADR 0004](0004-definicoes-da-v1.md). O resto do ADR 0004 continua valendo.

## Contexto
O piloto Entre Irmãos mostrou que a análise depende de números que hoje chegam por print ou declaração: gasto, conversas, custo por conversa, pedidos por canal. Com R$ 600/mês em mídia (`DECLARADO`) e nenhuma medição de pedido confirmado (`clients/entre-irmaos/TRACKING.md`), o PGI não consegue calcular custo por pedido. Em 2026-12-17 o responsável decidiu conectar o PGI às APIs do Meta e do Google e montar a medição (Pixel e o que mais ajudar).

Consulta à documentação oficial em 2026-12-17:
- O Meta mantém um servidor MCP oficial de anúncios (`https://mcp.facebook.com/ads`, lançado em 16/07/2026), com ferramentas de leitura (resultados, contas, qualidade do conjunto de dados) e de escrita (criar e editar campanhas, conjuntos e anúncios). Exige um app no Meta for Developers com o caso de uso do servidor MCP. Para gerenciar anúncios de outras empresas é preciso revisão do app e acesso avançado.
- O Google mantém um servidor MCP oficial do Google Ads (`googleads/google-ads-mcp`), que lê dados por GAQL e só altera recursos limitados (assets e rótulos), com namespaces que podem ser desligados. Contas de produção exigem o nível de acesso Explorer, Basic ou Standard no projeto do Google Cloud.
- O Google mantém um servidor MCP oficial do Google Analytics (`googleanalytics/google-analytics-mcp`), só de leitura.
- A Conversions API do Meta recebe eventos offline (pedido confirmado fora do site) com `action_source` `physical_store`, até 7 dias depois do evento.

Fontes no fim deste documento.

## Decisão

| # | Tema | Decisão |
|---|---|---|
| 1 | Forma de conexão | Conectores MCP oficiais, configurados em `.mcp.json`: `meta_ads`, `google_ads`, `google_analytics`. Nada de SDK ou cliente de API próprio para o que eles já fazem |
| 2 | Modo | **Somente leitura.** Cada conector tem uma lista de padrões de ferramentas de leitura em `.claude/hooks/integrations-policy.json`. Ferramenta fora da lista é tratada como execução (nível 5) e bloqueada (fail-closed) |
| 3 | Escrita | Continua desligada (`execution-policy.json`). Ligar escrita para qualquer tipo de ação exige ADR próprio, e cada ação continua exigindo aprovação registrada (`approval-policy.md`) |
| 4 | Código próprio | Só para o que os conectores não fazem: `integrations/pgi_integrations.py` (Python, biblioteca padrão) valida a planilha de pedidos confirmados, gera resumos sem dados pessoais e prepara eventos da Conversions API. Roda em simulação por padrão; enviar exige `--send`, que é ação de execução |
| 5 | Credenciais | Segredos no `.env` da máquina do responsável (fora do Git, ilegível para o Claude) ou em variáveis de ambiente do Windows. Login do Meta por OAuth no próprio conector. Nenhum segredo em `.mcp.json`, Skills, perfis ou logs |
| 6 | Medição no site | Pixel do Meta e GA4 instalados pelo Google Tag Manager, criados pelo responsável nas telas oficiais, com roteiro em `docs/integrations/guia-medicao-site.md` |
| 7 | Venda no WhatsApp | Planilha `data/imports/{cliente}/pedidos-confirmados.csv` (modelo em `templates/`), preenchida pela loja. É a fonte `CONFIRMADO` de pedido e receita |
| 8 | Classificação | Números lidos pelos conectores entram como `RASTREADO`, com data da leitura e janela de atribuição. Pedidos da planilha entram como `CONFIRMADO`; origem informada pelo cliente final, como `DECLARADO` |
| 9 | Isolamento | Contas de cada cliente registradas em `clients/{cliente}/TRACKING.md`. Agentes só consultam as contas do cliente da sessão. Credenciais do `.env` têm prefixo por cliente |
| 10 | Painel futuro | Resumos gravados em `data/processed/{cliente}/` em CSV/JSON padronizados, prontos para um painel ler sem tocar nas contas |

### Fora deste ADR
- Escrita nas contas (criar campanha, mudar verba ou lance, ativar ou pausar).
- WhatsApp Business Platform e Conversions API para mensagens (depende da conta do WhatsApp ligada ao portfólio).
- Conversões offline do Google Ads (depende de capturar o identificador de clique no site; entra depois da Etapa 3).
- CRMs.

## Consequências
- `pre-execution-check` deixa passar os três conectores; os demais conectores de anúncios, mensagens e CRM continuam bloqueados. Chamadas diretas às APIs por Bash ou WebFetch continuam bloqueadas.
- `approval-validator` passa a decidir leitura x escrita pela política de integrações, e trata scripts de `integrations/` como execução só quando usam `--send` (ou outra flag de execução).
- Permissões em `.claude/settings.json`: os três servidores habilitados, ferramentas de escrita conhecidas negadas por nome (segunda trava), `.mcp.json` e `tools_config.yaml` protegidos contra edição pelo Claude.
- O servidor do Google Ads roda com os namespaces de alteração desligados (`integrations/google-ads/tools_config.yaml`): terceira trava.
- Os nomes de ferramentas do Meta foram conferidos em fonte secundária; ao conectar, a lista real é conferida e a política, ajustada se preciso (`docs/integrations/guia-conexao.md`, passo final).
- Atender outros clientes pelo mesmo app do Meta vai exigir verificação do negócio e acesso avançado; isso entra antes do segundo cliente.
- Execução de conectores depende de `pipx` e do `gcloud` na máquina do responsável (passo a passo no guia).

## Fontes (consultadas em 2026-12-17)
- Meta: [anúncio do Ads MCP Server](https://developers.facebook.com/blog/post/2026/07/16/meta-ads-mcp-server/), [visão geral](https://developers.facebook.com/documentation/ads-commerce/ads-ai-connectors/ads-mcp-server/ads-mcp-server-overview), [regras para agentes](https://developers.facebook.com/documentation/ads-commerce/ads-ai-connectors/ads-mcp-server/ads-mcp-server-rules-best-practices), [níveis de acesso da Marketing API](https://developers.facebook.com/docs/marketing-api/access/), [eventos offline na Conversions API](https://developers.facebook.com/documentation/ads-commerce/conversions-api/offline-events)
- Google: [Google Ads MCP server](https://developers.google.com/google-ads/api/docs/developer-toolkit/mcp-server), [repositório google-ads-mcp](https://github.com/googleads/google-ads-mcp), [níveis de acesso da Google Ads API](https://developers.google.com/google-ads/api/docs/api-policy/access-levels), [Google Analytics MCP](https://docsearch.algolia.com/mcp/docs/repo/googleanalytics/google-analytics-mcp)
- Claude Code: [subagentes e ferramentas MCP](https://code.claude.com/docs/en/sub-agents)
