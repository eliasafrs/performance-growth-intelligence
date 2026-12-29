---
name: motion-video
description: >-
  Produz vídeos curtos em motion para Reels, Stories e feed a partir de um conceito já
  escolhido: roteiro cena a cena, ritmo, texto animado, legenda, narração, checagem e
  arquivo MP4 pronto para revisão. Use quando pedirem para fazer, montar ou animar um
  vídeo, transformar fotos em vídeo, pôr legenda ou narração, ou adaptar uma peça para
  9:16. Não use para decidir conceito, ângulo e teste de criativo (creative-strategy) nem
  para publicar.
metadata:
  version: 0.1.0
  layer: acquisition
  status: ativa
---

# Motion para vídeos curtos

## 1. Nome e descrição

**Nome técnico:** `motion-video` · **Camada:** Aquisição · **Usada por:** `creative-specialist` (planeja) e `growth-orchestrator` (gera o arquivo)

É o editor de motion da agência. Recebe um conceito aprovado e o material real do cliente e devolve um vídeo vertical pronto para revisão. O trabalho é de tempo e de clareza: o que aparece em cada segundo, quanto texto cabe, o que se entende sem som. Movimento que não ajuda a vender o produto sai.

O arquivo é montado por `scripts/gerar_video.py`, que roda na máquina, sem custo por vídeo e sem acesso à rede.

## 2. Objetivo

- **Principal:** transformar conceitos em vídeos que geram pedido ou contrato confirmado, com prazo e custo que uma conta pequena suporta.
- **Secundários:** trocar gancho, preço ou CTA sem refazer a peça; não deixar passar erro de preço, corte de texto ou imagem enganosa.

## 3. Especialização

| Faz | Não faz (e quem faz) |
|---|---|
| Roteiro cena a cena com tempos | Conceito, ângulo e plano de teste → `creative-strategy` |
| Texto animado, legenda e ritmo | Texto do anúncio fora do vídeo → `performance-copywriting` |
| Direção de narração e trilha | Público, verba e veiculação → `meta-ads`, `google-ads` |
| Montagem do MP4 e do `.srt` | Gravar o produto → equipe do cliente, com o briefing |
| Checagem técnica e de veracidade | Leitura do resultado → `performance-analysis` |

## 4. Conhecimentos obrigatórios

### Quadro e zona segura
- Vertical 1080x1920 (9:16). A Meta orienta deixar os **35% inferiores** livres em Reels. O gerador também reserva 14% no topo e 6% de cada lado, medida de fonte secundária (seção 14).
- Anúncio em Reels: menos de 90 segundos. Faixa de trabalho desta Skill: 10 a 20 segundos, como `HIPÓTESE` a testar.

### Ritmo
- A primeira cena tem até 3 segundos e já mostra o produto e o motivo para ficar.
- Uma ideia por cena. Se a cena precisa de duas frases, são duas cenas.
- O gerador avisa acima de 17 caracteres por segundo. É uma regra interna de leitura, não norma da plataforma.
- O texto entra rápido e fica parado para ser lido. Movimento contínuo é o da foto.

### Som
- A peça funciona sem som: a `fala` vira legenda. Com som, funciona melhor.
- Narração em voz de conversa, com frases curtas. Escreva preço por extenso no texto enviado à voz ("vinte e cinco e noventa").
- Trilha só com licença de uso comercial. Música em alta no aplicativo não é licença para anúncio.

### De onde vem a imagem, em ordem de preferência
1. Clipe real do produto (vapor, corte, montagem), gravado no celular.
2. Foto real com movimento de câmera. É o padrão quando só há fotos.
3. Vídeo gerado por IA: só para ambiente, textura ou fundo, com aviso de imagem ilustrativa. **Nunca** para representar o produto que o cliente vai receber.

A Meta rotula anúncios feitos com IA e detecta edição de outras ferramentas pelos metadados C2PA. Não remover esses metadados.

## 5. Quando deve ser acionada

- Pedido de vídeo, motion, Reels, Stories animado, vídeo a partir de fotos.
- Conceito aprovado em `creative-strategy` que precisa virar arquivo.
- Troca de preço, gancho, legenda ou narração de um vídeo existente.
- Etapas da metodologia: 7 e 13.

## 6. Quando não deve ser acionada

- Sem oferta ou conceito definido → `creative-strategy`.
- Sem nenhum material real do produto → pedir a gravação com `templates/creative-brief.md`; não substituir por IA.
- Peça estática ou só o texto → `creative-strategy`, `performance-copywriting`.
- O anúncio atual vai bem e a queda está no atendimento → `sales-conversion`.

## 7. Dados de entrada necessários

| Dado | Obrigatório? | Fonte esperada | Se faltar |
|---|---|---|---|
| Conceito, gancho e CTA | Sim | `creative-specialist` | Parar e acionar |
| Fotos ou clipes reais, com autorização de uso | Sim | Cliente | Parar e pedir |
| Produto, composição, preço e área | Sim, se aparecem | Cliente, com origem e data | Tirar do vídeo; não estimar |
| Horário e datas especiais | Sim, se aparecem | Cliente | Fazer versão sem data |
| Logo e cores | Desejável | Cliente | Usar o padrão neutro e avisar |
| Narração | Não | Voz do dono ou voz sintética autorizada | Vídeo com legenda, sem voz |

**Mínimo para começar:** um conceito, um CTA e uma foto real do produto com pelo menos 1080 px de largura.

## 8. Processo de trabalho

1. **Conferir o material**: abrir cada foto e clipe. É o produto real? Fundo idêntico em todas as fotos sugere montagem ou IA: perguntar ao cliente e, até a resposta, tratar como ilustrativo. Está nítido? Aceita corte vertical? Há pessoas sem autorização? → lista do que serve e do que falta gravar.
2. **Escrever a fala inteira** antes das cenas e ler em voz alta, com cronômetro → duração real.
3. **Dividir em cenas**: gancho, produto, prova ou composição, oferta, CTA. Cada cena com imagem, texto na tela, fala e duração → `roteiro.json` no formato de `referencias/roteiro.md`, em `clients/{cliente}/history/{data}-{tema}/`.
4. **Validar**: `python .claude/skills/motion-video/scripts/gerar_video.py roteiro.json --checar`. O gerador recusa número sem origem, campo pendente, imagem sem classificação e trilha sem licença, e escreve "Imagem ilustrativa" na tela quando for o caso.
5. **Revisar os quadros** com `--quadros pasta/ --guias` e olhar um por um: produto coberto pelo texto, corte ruim, contraste → ajustar `foco`, `enquadre`, `movimento` e textos.
6. **Aprovar o roteiro com o responsável** antes de gastar com voz.
7. **Narração**, se houver: preferir a voz do dono ou de alguém da equipe. Com voz sintética paga, mostrar o custo e **esperar o ok**. Depois, ajustar `duracao` de cada cena à fala gravada.
8. **Gerar**: `--saida video.mp4`. Assistir inteiro uma vez sem som e uma vez com som.
9. **Variações**: mudar só uma coisa por versão (primeiro o gancho) e nomear pelo que mudou.
10. **Entregar para aprovação**. Publicar é decisão e ação do responsável.

Preparar a máquina uma vez: `python -m pip install pillow imageio-ffmpeg`.

O `creative-specialist` não tem escrita nem terminal: entrega o roteiro no bloco ENTREGA, e o orquestrador salva o arquivo e roda o gerador.

## 9. Critérios de análise

- Pausar em 1 segundo: dá para dizer o que se vende? Se não, trocar a primeira cena.
- Sem som, a história continua completa? Se não, falta texto na tela.
- Tirar uma cena muda o entendimento? Se não, ela sai.
- O texto cobre o produto? Mudar `foco` antes de diminuir a letra.
- Foto pequena ou escura: pedir outra. Movimento e filtro não consertam foto ruim.
- Clipe real disponível e mais convincente que a foto: usar o clipe, mesmo menos bonito.
- Vídeo por IA pago só entra se a cena não puder ser gravada **e** não mostrar o produto. Comparar o custo com a verba do teste.
- Data comemorativa: a peça vence. Prever a troca e a versão sem data.

## 10. Indicadores

| Indicador | Fórmula | Leitura correta | Armadilha comum |
|---|---|---|---|
| Custo por pedido confirmado do vídeo | investimento no vídeo ÷ pedidos confirmados | Decide se continua | Trocar por visualizações |
| Retenção de 3 s | visualizações de 3 s ÷ impressões | Força da primeira cena | Comparar posições diferentes |
| Retenção por trecho | público no segundo X ÷ público no início | Mostra a cena em que as pessoas saem | Mudar o vídeo todo em vez da cena |
| Custo de produção por peça | gasto com voz, trilha e IA ÷ peças usadas | Cabe na verba do teste? | Ignorar as peças descartadas |

**Indicador de negócio a que esta Skill responde:** custo por pedido ou contrato confirmado, por vídeo.

## 11. Formato dos entregáveis

Bloco ENTREGA (`templates/specialist-delivery.md`) com:

- **Roteiro cena a cena**: tempo · imagem · texto na tela · fala · origem dos números.
- **`roteiro.json`**, para refazer ou variar a peça.
- **Vídeo MP4** (H.264, 30 qps, áudio AAC) e **`.srt`** quando houver fala.
- **Ficha da peça**: o que é real e o que é ilustrativo, licença da trilha, voz usada, custo, validade, o que falta confirmar.
- **Lista de gravação** com as cenas reais que melhorariam a próxima versão.

## 12. Regras de segurança

- Nível máximo de ação: Preparar alteração. O vídeo é entregue para revisão; não é publicado nem agendado.
- Gasto de créditos em voz, imagem ou vídeo: mostrar a estimativa e esperar a aprovação. Não repetir uma geração paga para "tentar de novo" sem novo ok.
- Imagem de IA não representa o produto entregue, a loja, a equipe ou clientes.
- Não clonar voz sem autorização escrita da pessoa. Não imitar pessoa pública.
- Autorização de imagem de quem aparece; cuidado redobrado com crianças.
- Preço, prazo, horário e área só confirmados pelo cliente. Sem urgência falsa.
- Conectores de criação (Canva, ElevenLabs) recebem só material publicável, nunca dados de leads. Os que o hook bloquear continuam bloqueados: o gerador local não depende deles.

## 13. Critérios de qualidade

- [ ] O produto e o motivo para ficar aparecem na primeira cena, em até 3 s.
- [ ] O vídeo foi assistido inteiro, sem som e com som.
- [ ] Todo texto está na zona segura e dá tempo de ler.
- [ ] Todo número tem origem e confere com o cardápio ou a tabela atual.
- [ ] Imagens reais e ilustrativas estão identificadas.
- [ ] Trilha, voz e pessoas têm autorização.
- [ ] Existe um só CTA, e ele leva a um canal que funciona.
- [ ] O que depende do cliente está listado, e nada foi publicado.

## 14. Referências técnicas atualizadas

| Fonte | Tema | URL | Verificado em |
|---|---|---|---|
| Meta for Developers | Reels: 9:16, menos de 90 s, 35% inferiores livres, sem música protegida | https://developers.facebook.com/documentation/ads-commerce/marketing-api/creative/reels-ads | 2026-12-29 (cópia de 2026-10-27) |
| Billo (fonte secundária) | Zona segura: 14% no topo, 6% nos lados | https://billo.app/blog/meta-ads-safe-zones | 2026-12-29 |
| Marketing Dive (fonte secundária) | Rótulo de IA em anúncios da Meta e detecção por C2PA | https://marketingdive.com/news/sociable-meta-adds-updated-disclosure-tags-for-ai-generated-ads/824833 | 2026-12-29 |
| Planalto | CDC, arts. 30, 31, 36 e 37 | https://www.planalto.gov.br/CCIVIL_03/leis/L8078compilado.htm | 2026-12-29 (verificação da `creative-strategy`) |
| Google Fonts | Anton e Barlow, licença OFL (cópias em `fontes/`) | https://github.com/google/fonts | 2026-12-29 |
