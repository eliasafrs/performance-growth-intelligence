# Guia do CRM leve com WhatsApp (etapa 1)

> ADR 0006 (aceito, etapa 1) · Conferido em 2026-12-17 · Caso de referência: Entre Irmãos (site Lovable no cPanel, pedidos pelo WhatsApp Business no celular).

Objetivo: saber **quantos pedidos pagos e quanto de receita** vieram de anúncio do Google, anúncio do Meta, Instagram orgânico, Google Maps e indicação. Nada muda no jeito de atender, só três hábitos: links com código, etiquetas e uma linha na planilha por pedido.

## 1. Subir o coletor no cPanel (uma vez, 10 minutos)

1. No gerenciador de arquivos do cPanel, abra a pasta do site (`public_html` ou a do domínio).
2. Envie `integrations/coletor-whatsapp/wa.php`.
3. Copie `config.exemplo.php` como `config.php` na mesma pasta e preencha o número do WhatsApp da loja (só dígitos, com 55 e DDD).
4. Teste: abra `https://SITE/wa.php?o=site` no celular. Deve abrir o WhatsApp da loja com "Olá! Quero fazer um pedido (cód. S-XXXX)".
5. Confira que apareceu a pasta `pgi-dados` **fora** de `public_html`, com `cliques-AAAA-MM.csv`.

Ao publicar uma versão nova do site pelo Lovable, suba só os arquivos do build: **não apague** `wa.php` nem `config.php`.

## 2. Trocar os links de WhatsApp

| Onde | Link |
|---|---|
| Botão do site | `https://SITE/wa.php?o=site` + os parâmetros da página (ver prompt abaixo) |
| Bio do Instagram | `https://SITE/wa.php?o=ig` |
| Página do Facebook | `https://SITE/wa.php?o=fb` |
| Perfil da Empresa no Google (botão de site/pedido) | `https://SITE/wa.php?o=gmb` |
| Anúncio do Meta que leva ao site | URL do site com `utm_source=instagram&utm_medium=paid&utm_campaign=NOME` (o botão repassa) |
| Anúncio do Google | URL final do site; o gclid entra sozinho com a marcação automática ligada |

**Atalho sem mexer no Lovable:** `integrations/coletor-whatsapp/pgi-wa.js` vai para a pasta do site e entra com `<script src="/pgi-wa.js" defer></script>` no `<head>` de cada `index.html`. Ele guarda gclid/fbclid/UTMs da primeira página e desvia todo link ou `window.open` para `wa.me/NUMERO` para o `wa.php`, levando o texto do carrinho em `msg`. Ao publicar de novo pelo Lovable, a linha do `<script>` some e precisa ser recolocada (ou use o prompt abaixo para deixar definitivo).

Prompt para o Lovable (troque `SITE`):

```text
No botão que finaliza o pedido no WhatsApp, em vez de abrir wa.me direto, abra
https://SITE/wa.php?o=site seguido dos parâmetros da URL atual da página
(gclid, gbraid, wbraid, fbclid, utm_source, utm_medium, utm_campaign, utm_content, utm_term),
guardados em sessionStorage na primeira página que o visitante abriu.
Se o carrinho monta um texto com os itens, passe esse texto no parâmetro "msg"
(o wa.php acrescenta o código no final e não grava o texto).
Não envie nome, telefone nem endereço para o wa.php. Não mude mais nada.
```

## 3. Etiquetas no WhatsApp Business

Crie 4 etiquetas: **Novo**, **Pedido feito**, **Entregue/Pago**, **Não fechou**. Toda conversa nova recebe **Novo**; o resto acompanha o pedido. Isso é o funil visível no celular.

## 4. Registrar cada pedido (menos de 20 segundos)

Uma linha por pedido em `pedidos-confirmados.csv` (Google Planilhas ou planilha no PC). Colunas em `integrations/README.md`; a nova é `codigo_origem`:

- Copie o código que veio no fim da primeira mensagem (ex.: `G-7K2M`). Sem código, deixe vazio.
- Pergunte sempre "Como nos conheceu?" e preencha `origem_declarada`, mesmo com código.
- `consentimento_marketing` = `sim` só quando o cliente autorizou o uso para medir anúncios.

## 5. Fechar a semana (Claude faz)

1. Baixe do cPanel os `cliques-*.csv` da pasta `pgi-dados` para `data/imports/{cliente}/cliques/`.
2. Exporte a planilha para `data/imports/{cliente}/pedidos-confirmados.csv`.
3. Rode:

```powershell
python integrations/pgi_integrations.py vendas-por-origem --cliente entre-irmaos
python integrations/pgi_integrations.py meta-conversoes --cliente entre-irmaos
python integrations/pgi_integrations.py google-conversoes --cliente entre-irmaos --conversao "Pedido confirmado"
```

- `vendas-por-origem.csv`: cliques, pedidos, receita, ticket e pedidos a cada 100 cliques por origem e mês, com `RASTREADO` ou `DECLARADO`. É o número que vai para o painel e para o custo por pedido.
- `meta-conversoes`: simulação; agora com `fbc` quando o pedido veio de clique com fbclid.
- `google-conversoes`: só gera `google-conversoes-offline.csv`. Para usar, crie no Google Ads uma ação de conversão "Importar > cliques" com o mesmo nome, espere algumas horas e envie o arquivo pelo Data Manager (ou Conversões > Uploads). Esse envio é ação de execução: só depois de aprovado.

## Limites

- Cliente que apaga o código ou chama pelo número salvo vira `DECLARADO`.
- Anúncio que leva **direto** ao WhatsApp (Click-to-WhatsApp) não passa pelo site: use na mensagem pronta do anúncio o texto com um código fixo `M-` por anúncio, ou espere a etapa 2 (API oficial, `ctwa_clid`).
- iFood e balcão não passam pelo coletor; continuam por `canal` e `origem_declarada`.
