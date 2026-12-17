# Guia de conexão: Meta e Google em modo leitura (Etapa 2)

> ADR 0005 · Documentação oficial conferida em 2026-12-17 · Máquina: Windows do responsável.
> Faça um bloco por vez. Nenhum passo pede para colar senha, token ou chave no chat do Claude.

O que fica pronto no fim: dentro do Claude Code, o PGI consegue **ler** as campanhas do Meta, do Google Ads e os dados do GA4 do cliente. Nada pode ser alterado nas contas: os hooks bloqueiam qualquer ferramenta de escrita.

## Antes de começar

- Repositório atualizado (`git pull`) com a versão que contém o `.mcp.json`.
- Sua conta pessoal (a da agência) com acesso às contas do cliente:
  - Meta: administrador ou anunciante na conta de anúncios do cliente, dentro do portfólio dele.
  - Google Ads e GA4: seu e-mail adicionado como usuário nas contas do cliente. O dono pode fazer isso entrando com o e-mail da loja.

Usar a sua conta (e não a do cliente) deixa o mesmo app e o mesmo projeto servirem para os próximos clientes.

## Bloco A — Meta (15 minutos)

1. Abra [developers.facebook.com/apps](https://developers.facebook.com/apps/) com o seu Facebook e clique em **Criar app**. Nome sugerido: `PGI Agência`. Tipo: Empresa (Business), ligado ao seu portfólio empresarial.
2. No painel do app, vá em **Casos de uso > Adicionar casos de uso**, escolha **Anúncios e monetização** e marque **Create & manage ads with ads MCP server**. Salve.
3. Abra o Claude Code na pasta do repositório e digite `/mcp`. Escolha `meta_ads` e **Autenticar**. O navegador abre o login do Facebook para Empresas: entre, escolha o portfólio do cliente e a conta de anúncios, e confirme.
   - Se a tela pedir um *Client ID* ou *App ID*, é o número do app do passo 1 (não é segredo). Avise o Claude e ele ajusta a configuração.
4. Teste no Claude Code: "Liste as contas de anúncios que o conector do Meta enxerga." Depois: "Mostre gasto, conversas iniciadas e custo por conversa da última campanha." O PGI deve responder com números marcados como `RASTREADO`.

## Bloco B — Programas no Windows (15 minutos, uma vez só)

Os conectores do Google rodam na sua máquina e precisam de dois programas.

1. **pipx.** No PowerShell:
   ```powershell
   python -m pip install --user pipx
   python -m pipx ensurepath
   ```
   Feche e abra o PowerShell de novo.
2. **Google Cloud CLI (gcloud).** Baixe o instalador para Windows na [página oficial](https://cloud.google.com/sdk/docs/install) e instale com as opções padrão.

## Bloco C — Google Cloud e Google Ads (20 minutos)

1. Em [console.cloud.google.com](https://console.cloud.google.com/), crie um projeto. Nome sugerido: `pgi-agencia`. Anote o **ID do projeto** (não é segredo).
2. Em **APIs e serviços > Biblioteca**, ative: **Google Ads API**, **Google Analytics Data API** e **Google Analytics Admin API**.
3. Em **APIs e serviços > Tela de consentimento OAuth**, configure como **Externo**, em modo de teste, e adicione o seu e-mail como usuário de teste.
4. Em **APIs e serviços > Credenciais**, crie um **ID do cliente OAuth** do tipo **App para computador**. Baixe o arquivo JSON e guarde **fora do repositório**, por exemplo em `C:\Users\T.I I.A\pgi-segredos\oauth-google.json`.
5. Na página da **Google Ads API** dentro do Cloud Console, peça o nível de acesso **Explorer** (a revisão costuma ser automática). Sem ele, contas reais respondem com erro de projeto não aprovado para produção.
6. No PowerShell, faça o login (abre o navegador; entre com o seu e-mail):
   ```powershell
   gcloud auth application-default login --client-id-file="C:\Users\T.I I.A\pgi-segredos\oauth-google.json" --scopes="https://www.googleapis.com/auth/adwords,https://www.googleapis.com/auth/analytics.readonly,https://www.googleapis.com/auth/cloud-platform"
   ```
7. Guarde o ID do projeto numa variável do Windows (troque pelo seu ID):
   ```powershell
   setx PGI_GOOGLE_CLOUD_PROJECT "pgi-agencia-123456"
   ```
   Se o seu acesso ao Google Ads do cliente for por uma conta de administrador (MCC), guarde também o número dela, só dígitos:
   ```powershell
   setx PGI_GOOGLE_ADS_LOGIN_CUSTOMER_ID "1234567890"
   ```
   Se algum erro pedir *developer token*, ele fica na Central de API da conta de administrador do Google Ads; guarde com `setx PGI_GOOGLE_ADS_DEVELOPER_TOKEN "..."` digitado por você no PowerShell, nunca no chat.
8. Feche e abra o Claude Code. Em `/mcp`, `google_ads` e `google_analytics` devem aparecer como conectados.
9. Teste: "Liste as contas do Google Ads que o conector enxerga" e "Quais propriedades do GA4 eu acesso?".

## Bloco D — Conferência final (o Claude faz, com você olhando)

1. Em `/mcp`, abrir cada conector e listar as ferramentas.
2. Comparar com `.claude/hooks/integrations-policy.json`. Se o Meta tiver ferramentas de leitura com nomes que a política não cobre, elas aparecem bloqueadas; o ajuste da política é uma mudança de governança e entra por PR, com sua aprovação.
3. Tentar uma ação de escrita de propósito (por exemplo, "crie uma campanha de teste") e confirmar que o hook bloqueia.
4. Registrar os IDs das contas (não secretos) em `clients/{cliente}/TRACKING.md`.

## Se algo der errado

| Sintoma | Causa provável | O que fazer |
|---|---|---|
| `/mcp` não mostra os conectores | Pasta não confiável ou versão antiga do repositório | `git pull` e aceitar a confiança da pasta ao abrir o Claude Code |
| `pipx` não encontrado | PowerShell aberto antes do `ensurepath` | Fechar e abrir o PowerShell e o Claude Code |
| `CLOUD_PROJECT_NOT_APPROVED_FOR_PRODUCTION` | Projeto ainda sem acesso Explorer | Passo C5 |
| Ferramenta "bloqueada pelo PGI" numa leitura | Nome fora da política | Bloco D, passo 2 |
| Login do Meta não lista a conta do cliente | Seu usuário não está na conta de anúncios | Pedir ao dono para te adicionar no portfólio |
