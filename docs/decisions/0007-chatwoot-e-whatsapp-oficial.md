# ADR 0007 — Etapa 2 do CRM: Chatwoot autohospedado e WhatsApp oficial em coexistência

- **Status:** aceito · **Data:** 2026-12-18 · **Decidido por:** Eliasaf (etapa 2 e servidor Oracle Cloud grátis, 2026-12-18)
- **Continua:** [ADR 0006](0006-crm-leve-com-whatsapp.md) (etapa 1 segue valendo para site, Instagram e Google).

## Contexto
A etapa 1 (código de origem + coletor + planilha) foi instalada e testada em 2026-12-18. O responsável pediu a etapa 2: caixa de entrada com várias pessoas atendendo e rastreio automático de anúncios que abrem o WhatsApp direto. Também pediu para não pagar servidor.

Consulta em 2026-12-18:
- Chatwoot autohospedado pede 4 núcleos e 4 GB de RAM para até 10 mil conversas/dia; Postgres, Redis e Sidekiq juntos. A imagem oficial `chatwoot/chatwoot` tem versões amd64 e arm64 (Docker Hub, tag v4.21.0).
- Chatwoot suporta coexistência no cadastro incorporado do WhatsApp desde a v4.5.0 (ago/2025), sem importar o histórico antigo. O autohospedado precisa de um app Meta do tipo Business com o produto WhatsApp e configuração de Login for Business (`WHATSAPP_APP_ID`, `WHATSAPP_CONFIGURATION_ID`, `WHATSAPP_APP_SECRET`).
- O Chatwoot já guarda o `referral` (inclusive `ctwa_clid`) da mensagem que abriu a conversa em `content_attributes.referral` (código em `app/services/whatsapp/incoming_message_service_helpers.rb`), e valida a assinatura da Meta. Não é preciso receptor próprio na frente dele.
- Oracle Cloud Always Free: Ampere A1 com 2 OCPU e 12 GB no total desde 15/06/2026; instâncias ociosas por 7 dias (CPU p95, rede e memória abaixo de 20%) podem ser recuperadas; recursos só na região de origem.

## Decisão

| # | Tema | Decisão |
|---|---|---|
| 1 | Caixa de entrada | Chatwoot autohospedado, versão fixa, `infra/chatwoot/` (Docker Compose + Caddy para HTTPS) |
| 2 | Servidor | Oracle Cloud Always Free, Ampere A1 (2 OCPU, 12 GB), Ubuntu, região São Paulo como região de origem. Plano B: VPS paga (Hostinger KVM 2, ~R$ 43/mês) |
| 3 | WhatsApp | Cloud API em coexistência com o app WhatsApp Business do celular, pelo cadastro incorporado do Chatwoot com app Meta da loja |
| 4 | Endereço | `atendimento.{domínio do cliente}`, registro A no DNS do cPanel apontando para o IP do servidor |
| 5 | Venda | Etiqueta `pago` + atributo `valor_pedido` na conversa. `pgi_integrations.py chatwoot-pedidos` lê (somente leitura) e grava `data/imports/{cliente}/pedidos-chatwoot.csv`; os demais comandos leem planilha + Chatwoot |
| 6 | Atribuição de anúncio | `ctwa_clid` do Chatwoot entra no Purchase com `action_source` `business_messaging` quando `{CLIENTE}_WHATSAPP_WABA_ID` estiver no `.env`. Envio continua exigindo `--send` e aprovação |
| 7 | Credenciais | Senhas do servidor geradas no próprio servidor (`.env` com permissão 600). Token do Chatwoot e IDs no `.env` local do PGI. Nada no Git nem no chat |
| 8 | Backup | `backup.sh` diário do Postgres, 14 dias |

## Consequências
- Custo de servidor zero enquanto a Oracle mantiver o plano grátis; o cadastro na Oracle pede cartão.
- Pré-requisitos do responsável: 2FA no Facebook, cartão na conta do WhatsApp (obrigatório desde 01/10/2026), app WhatsApp Business 2.24.17+, conta Oracle.
- Risco de recuperação por ociosidade: monitorar; se acontecer, restaurar backup na VPS paga.
- Risco de a coexistência não aceitar o app próprio da loja: testar antes de mudar a rotina; plano B é um provedor oficial (BSP) com coexistência, a cotar.
- O hook `pre-execution-check` continua bloqueando conectores MCP de CRM; a leitura do Chatwoot é feita só pelo script, com token da própria loja.
- Dados pessoais (conversas) ficam no servidor da loja no Brasil; acesso só da loja e do PGI.

## Fontes (consultadas em 2026-12-18)
- [Chatwoot — requisitos do autohospedado](https://developers.chatwoot.com/self-hosted/deployment/requirements)
- [Chatwoot — coexistência (v4.5.0)](https://www.chatwoot.com/blog/enhanced-whatsapp-templates-coexistence-and-small-fixes)
- [Chatwoot — cadastro incorporado no autohospedado](https://developers.chatwoot.com/self-hosted/configuration/features/integrations/whatsapp-embedded-signup)
- [Chatwoot — docker-compose.production.yaml oficial](https://github.com/chatwoot/chatwoot/blob/develop/docker-compose.production.yaml)
- [Oracle — Always Free Resources](https://docs.oracle.com/en-us/iaas/Content/FreeTier/resourceref.htm) e [InfoQ, corte de junho/2026](https://infoq.com/news/2026/07/oracle-cloud-free-tier-limits/)
- [Meta — preços do WhatsApp Business Platform](https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing)
- [Meta — Conversions API for Business Messaging](https://developers.facebook.com/docs/marketing-api/conversions-api/business-messaging)
