# Segurança, credenciais e LGPD

Vale para o orquestrador, todos os agentes e todas as Skills. O que está marcado com **[hook]** também é bloqueado automaticamente por `.claude/hooks/pre-execution-check`.

## Credenciais
- Nunca gravar senhas, tokens, chaves de API, IDs de app com segredo ou cookies em Skills, perfis de cliente, relatórios, templates ou logs. **[hook]**
- Nunca ler ou editar `.env`, pastas `secrets/`, arquivos `*credential*`, `*.pem`, `*.key`. **[hook + permissões]**
- Se o usuário colar uma credencial na conversa: não repetir, não registrar em arquivo, avisar que credenciais não devem ser compartilhadas nesta fase e sugerir que ela seja revogada se for real.
- Integrações futuras usam variáveis de ambiente fora do repositório e permissões mínimas (somente leitura primeiro).

## Rede e integrações
- Meta Ads, Google Ads e GA4 só pelos conectores MCP oficiais de `.mcp.json` (`meta_ads`, `google_ads`, `google_analytics`), e só com ferramentas de leitura listadas em `.claude/hooks/integrations-policy.json` (ADR 0005). Ferramenta fora da lista é tratada como execução e bloqueada. **[hook + permissões]**
- Chamadas diretas às APIs (Bash, WebFetch) continuam proibidas, assim como qualquer conector de mensagens ou CRM (WhatsApp, HubSpot, RD Station, Pipedrive, Kommo). **[hook + permissões]**
- Comandos de rede no Bash (curl, wget, ssh...) são bloqueados. **[hook]** Para consultar documentação oficial, usar WebFetch ou WebSearch.
- `integrations/pgi_integrations.py` roda em simulação; com `--send` vira ação de execução. **[hook]**
- Credenciais das integrações: login OAuth dos conectores, `.env` local com prefixo do cliente ou variáveis de ambiente do Windows. Nunca em `.mcp.json`. `.mcp.json` e `integrations/google-ads/tools_config.yaml` só são alterados por pessoas. **[permissões]**

## Dados pessoais (LGPD, Lei 13.709/2018)
- Dados de leads e clientes finais (nome, telefone, e-mail, endereço, conversas) só entram em `data/imports/` e `data/processed/`, que ficam fora do Git.
- Relatórios e perfis usam dados agregados. Quando um caso individual for necessário, identificar o lead por um código, nunca por nome ou telefone.
- Usar só os dados necessários para a tarefa (minimização). Não cruzar dados pessoais de clientes diferentes.
- Nenhuma recomendação de comunicação (WhatsApp, e-mail, SMS) sem base legal registrada e respeito a pedidos de descadastro.
- Pedidos de exclusão de dados de um titular: registrar e tratar com o responsável; não resolver por conta própria.

## Auditoria
- Toda chamada de ferramenta é registrada em `logs/audit.jsonl` (sem conteúdo, com credenciais mascaradas). **[hook]**
- Não apagar nem editar `logs/` manualmente.

## Arquivos de governança
- `.claude/settings.json` e `.claude/hooks/` só são alterados por pessoas. **[permissões]**
