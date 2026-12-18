# ADR 0006 — CRM leve do PGI com WhatsApp e rastreio de vendas por origem

- **Status:** aceito (etapa 1) · **Data:** 2026-12-17 · **Decidido por:** Eliasaf, 2026-12-18
- **Complementa:** item 7 ("CRM: em aberto") do [ADR 0004](0004-definicoes-da-v1.md) e o item "Conversões offline do Google Ads" deixado fora do [ADR 0005](0005-integracoes-com-plataformas.md).

## Contexto
Em 2026-12-17 o responsável pediu um CRM que conecte o WhatsApp e rastreie as vendas que vêm do Google e do Meta, gratuito ou desenvolvido pelo PGI. No piloto Entre Irmãos, 45 dos ~50 pedidos de delivery por mês chegam pelo WhatsApp (`DECLARADO`, dono, 2026-12-15), e o custo por conversa no Meta é conhecido (R$ 28,53, `RASTREADO`), mas não o custo por pedido.

Consulta em 2026-12-17:
- Planos gratuitos de CRM (HubSpot, Bitrix24, Zoho, Agendor, RD CRM) não trazem WhatsApp oficial no plano grátis, segundo comparativo publicado por um fornecedor (SocialHub). Ferramentas que espelham o WhatsApp Web violam os termos da Meta.
- WhatsApp Business Platform: desde 01/10/2026, 1.000 mensagens de atendimento grátis por número por mês; cartão cadastrado obrigatório para continuar respondendo; conversas vindas de anúncio Click-to-WhatsApp abrem janela gratuita.
- Conversions API for Business Messaging: o Purchase ligado ao anúncio usa o `ctwa_clid`, que só chega pelos webhooks da Cloud API (ou On-Premises).
- Coexistência: o mesmo número funciona no app WhatsApp Business e na Cloud API (app 2.24.17+, histórico de até 6 meses sincronizado; listas de transmissão viram só leitura).
- Chatwoot (código aberto) usa a Cloud API, mas não guarda o `referral`/`ctwa_clid` sozinho (relato da comunidade n8n).
- Importação de conversões offline do Google Ads por arquivo é "legacy"; o Google recomenda o Data Manager. Colunas: Google Click ID, Conversion Name, Conversion Time, Conversion Value, Conversion Currency, Order ID; linha `Parameters:TimeZone=`.

## Decisão proposta

| # | Tema | Decisão |
|---|---|---|
| 1 | Etapa 1 (agora) | Sem CRM contratado. WhatsApp Business do celular + **código de origem** em todo link de WhatsApp + registro de pedidos (`pedidos-confirmados.csv` com a coluna opcional `codigo_origem`) |
| 2 | Coletor de cliques | `integrations/coletor-whatsapp/wa.php` no cPanel do site: gera o código, grava clique (gclid/gbraid/wbraid, fbc/fbp, UTMs) em CSV **fora de `public_html`** e redireciona ao `wa.me` com a mensagem pronta. Sem nome, telefone, IP ou conversa |
| 3 | Atribuição | `pgi_integrations.py vendas-por-origem`: código casado com clique anterior ao pedido (até 30 dias) = `RASTREADO`; código sem clique baixado = `RASTREADO` pelo prefixo; sem código = `DECLARADO` (resposta do cliente) |
| 4 | Meta | `meta-conversoes` acrescenta `fbc`/`fbp` (sem hash) ao Purchase quando o pedido casa com um clique |
| 5 | Google | `google-conversoes` só **gera** o arquivo de conversões offline com gclid. Quem envia é uma pessoa no Google Ads (Data Manager ou Uploads), depois de aprovado |
| 6 | Consentimento | Relatórios internos agregados usam todos os pedidos. Enviar qualquer dado de pedido ao Meta ou ao Google exige `consentimento_marketing` = `sim` |
| 7 | Etapa 2 (depois) | Chatwoot + Cloud API em coexistência, com receptor do PGI guardando o `ctwa_clid`. Exige servidor (custo a cotar), 2FA no Facebook, verificação do negócio, cartão no WhatsApp e novo ADR |
| 8 | Multi-cliente | Coletor e comandos são genéricos; cada cliente tem seu `config.php`, sua pasta `pgi-dados` e `data/imports/{cliente}/cliques/` |

## Consequências
- Custo por pedido por canal passa a ser medível sem conta nova nem mensalidade.
- Depende da disciplina de quem atende: anotar o código e perguntar a origem. O guia `docs/integrations/guia-crm-whatsapp.md` dá o roteiro.
- Código apagado pelo cliente ou contato direto pelo número salvo caem para `DECLARADO`.
- Os CSVs de cliques contêm identificadores de clique: dado pessoal pseudonimizado. Ficam no servidor fora da pasta pública e, no PGI, só em `data/imports/` (fora do Git).
- A faixa de cookies (consentimento) do site continua pendente e é pré-requisito para ler `_fbp`/`_fbc` em produção (ver `guia-medicao-site.md`).

## Fontes (consultadas em 2026-12-17)
- [Meta — Pricing on the WhatsApp Business Platform](https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing)
- [Meta — Conversions API for Business Messaging](https://developers.facebook.com/docs/marketing-api/conversions-api/business-messaging)
- [Zernio — WhatsApp Coexistence Explained (28/10/2026)](https://zernio.com/blog/whatsapp-coexistence)
- [SocialHub — CRM WhatsApp gratuito 2026](https://www.socialhub.pro/blog/crm-whatsapp-gratuito-2026/) (fornecedor; conferir planos no site de cada CRM)
- [Comunidade n8n — referral do Click-to-WhatsApp no Chatwoot](https://community.n8n.io/t/capture-facebook-click-to-whatsapp-ad-id-ref-and-send-to-chatwoot-via-n8n/284723)
- [Google Ads — Import conversions from ad clicks using files (legacy)](https://support.google.com/google-ads/answer/7014069)
