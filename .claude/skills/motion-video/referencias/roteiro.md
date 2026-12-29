# Formato do roteiro (`roteiro.json`)

Os caminhos de arquivo são relativos à pasta do roteiro. Fotos, clipes e áudios do cliente ficam em `clients/{cliente}/`; se mostrarem pessoas identificáveis ou conversas, em `data/imports/` (fora do Git).

## Campos gerais

| Campo | Obrigatório? | O que é |
|---|---|---|
| `formato` | Não | `vertical` (1080x1920, padrão, Reels e Stories) ou `feed` (1080x1350) |
| `fps` | Não | Quadros por segundo; padrão 30 |
| `cores` | Não | `fundo`, `texto`, `destaque`, `texto_destaque`, em hexadecimal, da marca do cliente |
| `logo` | Não | Aparece nas cenas sem imagem (encerramento) |
| `narracao` | Não | MP3 ou WAV; `narracao_inicio` atrasa a entrada, em segundos |
| `trilha` | Não | Música; exige `licenca_trilha` com a fonte e a permissão de uso comercial. Abaixa sozinha quando há voz |
| `legenda_na_tela` | Não | `true` (padrão) escreve a `fala` na tela |
| `cenas` | Sim | Lista, na ordem do vídeo |

## Campos de cada cena

| Campo | O que é |
|---|---|
| `duracao` | Segundos. Obrigatório |
| `imagem` ou `video` | Um dos dois, ou nenhum (cena de encerramento com fundo liso) |
| `inicio` | Segundo em que o clipe começa a ser usado |
| `material` | `real` (o produto entregue) ou `ilustrativo`. Obrigatório com imagem ou clipe. No ilustrativo, o gerador escreve "Imagem ilustrativa" na tela |
| `enquadre` | `cobrir` (padrão) preenche o quadro e corta os lados; `inteiro` mostra o produto inteiro de uma foto deitada e funde as bordas com a cor de fundo. `tamanho` (padrão 1.3) é a largura da foto em relação ao quadro |
| `foco` | `[x, y]` de 0 a 1: ponto da foto que fica no centro do quadro |
| `movimento` | `aproximar` (padrão), `afastar`, `subir`, `descer`, `parado` |
| `etiqueta`, `titulo`, `texto`, `destaque` | Textos na tela, de cima para baixo. `destaque` vira placa (preço, contato) |
| `fala` | O que a narração diz na cena. Vira legenda na tela e arquivo `.srt` |
| `origem` | Obrigatório se houver número: `CONFIRMADO`, `PÚBLICO`, `DECLARADO`..., com fonte e data |

## Exemplo (o que está entre chaves vem do cliente; o gerador recusa chaves não preenchidas)

```json
{
  "formato": "vertical",
  "cores": {"fundo": "#14100D", "destaque": "#F2B233"},
  "logo": "midia/logo.png",
  "cenas": [
    {"duracao": 2.5, "imagem": "midia/close.jpg", "material": "real", "foco": [0.5, 0.6],
     "titulo": "{o que a imagem mostra}", "fala": "{gancho falado}"},
    {"duracao": 4, "video": "midia/montagem.mp4", "inicio": 1.5, "material": "real",
     "titulo": "{nome do produto}", "texto": "{composição real}", "destaque": "{preço}",
     "fala": "{demonstração}", "origem": "{rótulo, fonte e data}"},
    {"duracao": 3, "titulo": "{ação pedida}", "texto": "{área atendida}", "destaque": "{contato}",
     "fala": "{CTA}", "origem": "{rótulo, fonte e data}"}
  ]
}
```
