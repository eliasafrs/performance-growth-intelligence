# Segurança, credenciais e LGPD

Vale para o orquestrador, todos os agentes e todas as Skills. O que está marcado com **[hook]** também é bloqueado automaticamente por `.claude/hooks/pre-execution-check`.

## Credenciais
- Nunca gravar senhas, tokens, chaves de API, IDs de app com segredo ou cookies em Skills, perfis de cliente, relatórios, templates ou logs. **[hook]**
- Nunca ler ou editar `.env`, pastas `secrets/`, arquivos `*credential*`, `*.pem`, `*.key`. **[hook + permissões]**
- Se o usuário colar uma credencial na conversa: não repetir, não registrar em arquivo, avisar que credenciais não devem ser compartilhadas nesta fase e sugerir que ela seja revogada se for real.
- Integrações futuras usam variáveis de ambiente fora do repositório e permissões mínimas (somente leitura primeiro).

## Rede e integrações
- Fase 1: nenhuma chamada a APIs de anúncios, mensagens ou CRM (Meta, Google Ads, GA4 Admin/Data, WhatsApp, HubSpot, RD Station, Pipedrive, Kommo). **[hook + permissões]**
- Comandos de rede no Bash (curl, wget, ssh...) são bloqueados. **[hook]** Para consultar documentação oficial, usar WebFetch ou WebSearch.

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
