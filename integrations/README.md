# integrations/

Código próprio do PGI para o que os conectores MCP oficiais não fazem (ADR 0005).
Leitura de Meta, Google Ads e GA4 é feita pelos conectores (`.mcp.json`), não por aqui.

| Arquivo | Papel |
|---|---|
| `pgi_integrations.py` | Valida a planilha de pedidos confirmados, gera resumo sem dados pessoais e prepara (ou envia, com `--send`) eventos da Conversions API do Meta |
| `coletor-whatsapp/wa.php` | Coletor de cliques para o cPanel do site: gera o código de origem, grava o clique fora da pasta pública e abre o WhatsApp (ADR 0006, `docs/integrations/guia-crm-whatsapp.md`) |
| `coletor-whatsapp/pgi-wa.js` | Script do site que desvia os links de WhatsApp para o coletor |
| `../infra/chatwoot/` | Instalação do Chatwoot (ADR 0007, `docs/integrations/guia-chatwoot-oracle.md`) |
| `google-ads/tools_config.yaml` | Liga só os namespaces de leitura do conector do Google Ads |

Python 3.9+, só biblioteca padrão. Nada para instalar.

## Planilha de pedidos confirmados

1. Copie `templates/pedidos-confirmados.csv` para `data/imports/{cliente}/pedidos-confirmados.csv` (pasta fora do Git).
2. Uma linha por pedido. Separador `;` ou `,`. Valores com vírgula decimal são aceitos.

| Coluna | Como preencher |
|---|---|
| `pedido_id` | Código interno (P0001, P0002...). Nunca nome nem telefone |
| `data`, `hora` | `AAAA-MM-DD` e `HH:MM` (horário de Brasília) |
| `canal` | `whatsapp`, `ifood`, `balcao`, `site`, `telefone`, `outro` |
| `valor_total`, `taxa_entrega` | Em reais |
| `origem_declarada` | Resposta do cliente a "como nos conheceu?": `instagram`, `facebook`, `google`, `indicacao`, `ifood`, `passou_na_frente`, `cliente_antigo`, `outro`, `nao_perguntado` |
| `bairro` | Bairro de entrega |
| `telefone` | Só se `consentimento_marketing` = `sim`. Nunca sai da máquina em texto: vai criptografado (hash SHA-256) |
| `consentimento_marketing` | `sim` só se o cliente autorizou o uso dos dados para medir anúncios |
| `status` | `confirmado` ou `cancelado` |
| `codigo_origem` | Opcional. Código que veio no fim da primeira mensagem do cliente (ex.: `G-7K2M`), gerado pelo coletor |

## Comandos

```powershell
python integrations/pgi_integrations.py pedidos-resumo --cliente entre-irmaos
python integrations/pgi_integrations.py meta-conversoes --cliente entre-irmaos
python integrations/pgi_integrations.py vendas-por-origem --cliente entre-irmaos
python integrations/pgi_integrations.py google-conversoes --cliente entre-irmaos --conversao "Pedido confirmado"
```

- `pedidos-resumo` grava `data/processed/{cliente}/pedidos-resumo.csv`: pedidos, receita e ticket médio por semana, canal e origem declarada. É o arquivo que um painel futuro lê.
- `meta-conversoes` roda em **simulação**: conta quantos pedidos poderiam virar evento e grava uma prévia sem dados pessoais. Pedidos sem consentimento, sem telefone válido, cancelados ou com mais de 7 dias ficam de fora (o Meta recusa eventos com mais de 7 dias).
- `meta-conversoes --send` envia de verdade ao conjunto de dados do cliente. É ação de execução: dentro do Claude Code os hooks bloqueiam enquanto a execução estiver desligada, e depois exigem aprovação registrada. Credenciais no `.env` (modelo em `.env.example`). Use antes `--test-event-code` com o código da tela "Testar eventos".

- `vendas-por-origem` cruza pedidos e cliques do coletor (`data/imports/{cliente}/cliques/*.csv`) e grava `vendas-por-origem.csv`: origem `RASTREADO` quando o código casa com um clique, `DECLARADO` quando só há a resposta do cliente.
- `google-conversoes` só gera `google-conversoes-offline.csv` (pedidos com gclid e consentimento). O envio ao Google Ads é feito por uma pessoa, depois de aprovado.
- `chatwoot-pedidos` lê no Chatwoot da loja (somente leitura) as conversas com etiqueta `pago` e grava `pedidos-chatwoot.csv`; os outros comandos leem esse arquivo junto com a planilha.
- Com cliques baixados, `meta-conversoes` acrescenta `fbc`/`fbp` ao evento.

## Testes

`tests/test_integrations.py` e `tests/test_crm_whatsapp.py`, rodados por `tests/run-phase1.sh`. Nenhum teste acessa a rede.
