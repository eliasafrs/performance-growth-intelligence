# Guia da etapa 2: Chatwoot no Oracle Cloud grátis + WhatsApp oficial

> ADR 0007 · Conferido em 2026-12-18. Quem faz cada passo está entre colchetes.

## A. Antes de começar [responsável]
1. **Facebook:** ativar a autenticação em dois fatores na conta que administra o portfólio da loja.
2. **WhatsApp Manager > Pagamentos:** cadastrar cartão de crédito na conta do WhatsApp da loja.
3. **Celular da loja:** atualizar o WhatsApp Business (2.24.17 ou mais novo).

## B. Conta Oracle Cloud [responsável, 15 min]
1. Entrar em oracle.com/br/cloud/free e clicar em "Comece gratuitamente".
2. Região de origem (Home Region): **Brazil East (São Paulo)**. Não dá para trocar depois.
3. O cadastro pede cartão para confirmar identidade. Senha e código de verificação são seus; não passe no chat.
4. Ao terminar, deixe o console da Oracle logado no Chrome e avise.

## C. Servidor [Claude, pelo console logado]
1. Criar instância **VM.Standard.A1.Flex**, 2 OCPU, 12 GB, Ubuntu 24.04, IP público.
2. Liberar portas 80 e 443 na lista de segurança da rede (VCN).
3. Pelo Cloud Shell do console: copiar `infra/chatwoot/`, criar o registro A `atendimento` no cPanel apontando para o IP e rodar `sudo DOMINIO=atendimento.entreirmaosburguer.com.br bash instalar.sh`.
4. Agendar `backup.sh` às 4h.

## D. Chatwoot [Claude + responsável]
1. Abrir `https://atendimento.entreirmaosburguer.com.br`, criar o administrador (senha sua).
2. Criar etiquetas `novo`, `pedido-feito`, `pago`, `nao-fechou` e atributos de conversa `valor_pedido` (número), `taxa_entrega` (número), `origem_declarada` (lista), `bairro` (texto), `consentimento_marketing` (lista sim/nao).
3. Criar respostas rápidas: cardápio, taxa de entrega, horário.

## E. WhatsApp em coexistência [Claude prepara, responsável confirma]
1. Meta for Developers: app do tipo **Business** no portfólio da loja, produto WhatsApp, configuração de Login for Business com a variação de cadastro incorporado do WhatsApp.
2. No Chatwoot (Super Admin > App Config > WhatsApp Embedded): `WHATSAPP_APP_ID`, `WHATSAPP_CONFIGURATION_ID`, `WHATSAPP_APP_SECRET`.
3. Caixa de entrada nova > WhatsApp > Configuração rápida com a Meta > **conectar número existente do app WhatsApp Business**. O responsável confirma no celular.
4. Teste: mensagem do seu número chega no Chatwoot e no celular; resposta sai dos dois.

## F. Vendas no PGI [Claude, toda semana]
1. Quem atende marca a conversa com `pago` e preenche `valor_pedido` (e o resto, se souber).
2. No `.env` local: `ENTRE_IRMAOS_CHATWOOT_URL`, `_CONTA`, `_TOKEN`, `_WHATSAPP_WABA_ID` (veja `.env.example`).
3. `python integrations/pgi_integrations.py chatwoot-pedidos --cliente entre-irmaos`, depois `vendas-por-origem` e `meta-conversoes` (simulação).

## Se algo der errado
- **Oracle recuperou a instância:** restaurar o último backup numa VPS paga (ADR 0007, plano B).
- **Coexistência recusada:** continuar na etapa 1 e cotar um provedor oficial (BSP).
- **Servidor fora do ar:** o celular continua recebendo; o Chatwoot sincroniza mensagens novas quando voltar.
