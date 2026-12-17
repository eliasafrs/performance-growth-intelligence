# Guia de medição no site: Tag Manager, Pixel do Meta e GA4 (Etapa 3)

> ADR 0005 · Conferido em 2026-12-17 · Caso de referência: site feito no Lovable e publicado no cPanel, com carrinho que finaliza o pedido no WhatsApp.

O objetivo é medir as três ações que importam antes da venda, **sem chamar nenhuma delas de venda**: visita, item adicionado ao carrinho e clique em "finalizar no WhatsApp". A venda só existe quando a loja confirma o pedido (planilha de pedidos confirmados, Etapa 4).

| Ação no site | Evento no GA4 | Evento no Meta | Leitura correta |
|---|---|---|---|
| Página aberta | `page_view` (automático) | `PageView` | Tráfego |
| Item adicionado | `add_to_cart` | `AddToCart` | Interesse |
| Clique em finalizar no WhatsApp | `pedido_whatsapp` (marcar como evento-chave) | `InitiateCheckout` | Intenção de compra. **Não é venda** |

## 1. Criar as contas (você, 20 minutos)

1. **Tag Manager:** [tagmanager.google.com](https://tagmanager.google.com/) > Criar conta > contêiner **Web** com o domínio do site. Anote o ID `GTM-XXXXXXX` (não é segredo).
2. **GA4:** [analytics.google.com](https://analytics.google.com/) > Administrador > Criar propriedade. Fuso **São Paulo**, moeda **Real (BRL)**. Crie um fluxo de dados **Web** com o domínio. Anote o ID de medição `G-XXXXXXX`.
3. **Pixel (conjunto de dados) do Meta:** no [Gerenciador de Eventos](https://business.facebook.com/events_manager2), dentro do portfólio do cliente: Conectar fontes de dados > Web > nome `Entre Irmãos - Site`. Quando perguntar como instalar, escolha instalar manualmente e copie só o **ID do conjunto de dados** (números).

Os três IDs vão para `clients/{cliente}/TRACKING.md`. Eles aparecem no código do site, então não são segredo.

## 2. Pôr o Tag Manager no site (Lovable)

O jeito certo é pelo Lovable, porque uma edição direta no cPanel é apagada na próxima publicação. Cole no chat do Lovable, trocando `GTM-XXXXXXX`:

```text
Adicione o Google Tag Manager com o ID GTM-XXXXXXX:
1. O script do GTM no <head> do index.html, o mais alto possível, e o <noscript> logo após a abertura do <body>.
2. Crie window.dataLayer = window.dataLayer || [] antes do script.
3. Quando o cliente adicionar um item ao carrinho, faça:
   window.dataLayer.push({ event: 'adicionar_carrinho', value: <preço do item>, currency: 'BRL', item_name: '<nome do item>' })
4. Quando o cliente clicar no botão que finaliza o pedido no WhatsApp, antes de abrir o WhatsApp, faça:
   window.dataLayer.push({ event: 'pedido_whatsapp', value: <total do carrinho>, currency: 'BRL', num_items: <quantidade de itens> })
5. Abra o WhatsApp em nova aba (ou espere 300 ms antes de redirecionar), para as tags terem tempo de disparar.
6. Não envie nome, telefone, endereço nem texto da mensagem para o dataLayer.
Não mude mais nada no site.
```

Depois, gere a versão de produção (build) e suba os arquivos para a pasta do site no cPanel (`public_html` ou a pasta do domínio), como já é feito hoje.

## 3. Configurar o Tag Manager (o Claude prepara, você clica)

Variáveis da camada de dados: `value`, `currency`, `item_name`, `num_items`.

| Tag | Tipo | Disparo |
|---|---|---|
| GA4 — configuração | Tag do Google, ID `G-XXXXXXX` | Inicialização, todas as páginas |
| GA4 — add_to_cart | Evento GA4 `add_to_cart`, com `value` e `currency` | Evento personalizado `adicionar_carrinho` |
| GA4 — pedido_whatsapp | Evento GA4 `pedido_whatsapp`, com `value` e `currency` | Evento personalizado `pedido_whatsapp` |
| Meta — base | HTML personalizado com o código base do Pixel e o ID do conjunto de dados | Todas as páginas e "Mudança de histórico" (o site é de página única) |
| Meta — AddToCart | HTML personalizado: `fbq('track','AddToCart',{value:{{value}},currency:'BRL'})` | Evento `adicionar_carrinho` |
| Meta — InitiateCheckout | HTML personalizado: `fbq('track','InitiateCheckout',{value:{{value}},currency:'BRL',num_items:{{num_items}}})` | Evento `pedido_whatsapp` |

**Consentimento (LGPD):** as tags do Meta e do GA4 usam cookies de marketing e estatística. Antes de publicar, o dono decide como avisar e pedir consentimento (faixa de cookies no site). Até essa decisão, o Claude marca a pendência como risco no plano; não publicamos as tags do Meta sem ela.

## 4. Testar antes de publicar

1. Modo **Visualizar** do Tag Manager: adicionar um item e clicar em finalizar. As tags de `adicionar_carrinho` e `pedido_whatsapp` devem disparar uma vez cada.
2. GA4 > Administrador > **DebugView**: os eventos aparecem com valor em BRL.
3. Gerenciador de Eventos > **Testar eventos**: `PageView`, `AddToCart` e `InitiateCheckout` chegam.
4. Publicar o contêiner. No GA4, marcar `pedido_whatsapp` como **evento-chave**.

## 5. Depois de medir

- Ligar o GA4 ao Google Ads (Administrador > Links de produtos) e importar `pedido_whatsapp` como conversão secundária. A conversão principal continua sendo pedido confirmado, quando houver.
- No Meta, campanhas de vendas no site podem otimizar para `InitiateCheckout` só como etapa intermediária e com volume suficiente; a leitura de resultado é sempre pedido confirmado (Skill `meta-ads`).
- A planilha de pedidos confirmados e o envio à Conversions API estão em `integrations/README.md`.
