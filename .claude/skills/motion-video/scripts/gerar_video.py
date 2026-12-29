#!/usr/bin/env python3
"""Gera um vídeo curto (MP4) a partir de um roteiro em JSON, fotos, clipes e narração.

Uso:
    python gerar_video.py roteiro.json --checar            só valida o roteiro
    python gerar_video.py roteiro.json --saida video.mp4   valida e gera o vídeo
    python gerar_video.py roteiro.json --quadros pasta/    um PNG por cena, para revisão
Opções: --guias desenha a zona segura (nunca na versão final); --rascunho gera em meia resolução.

Precisa de Python 3.9+, Pillow e ffmpeg (no PATH ou pelo pacote imageio-ffmpeg):
    python -m pip install pillow imageio-ffmpeg
Não acessa a rede e não publica nada. Formato do roteiro: ../referencias/roteiro.md
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

FONTES = Path(__file__).resolve().parent.parent / "fontes"
# largura, altura, margens livres (topo, base, lados) como fração do quadro
FORMATOS = {
    "vertical": (1080, 1920, 0.14, 0.35, 0.06),  # Reels e Stories
    "feed": (1080, 1350, 0.05, 0.05, 0.06),      # 4:5
}
ENQUADRES = ("cobrir", "inteiro")
MOVIMENTOS = ("aproximar", "afastar", "subir", "descer", "parado")
ORIGENS = ("CONFIRMADO", "RASTREADO", "DECLARADO", "ESTIMADO", "PÚBLICO")
CAMPOS_TEXTO = ("etiqueta", "titulo", "texto", "destaque")
CORES = {"fundo": "#14100D", "texto": "#FFFFFF", "destaque": "#F2B233", "texto_destaque": "#14100D"}
DURACAO_MAXIMA = 90
LEITURA = 17  # caracteres por segundo; acima disso o texto não dá tempo de ler
ENTRADA = 0.45  # segundos da animação de entrada


# ---------------------------------------------------------------- validação
def carregar(caminho: Path) -> dict:
    return json.loads(caminho.read_text(encoding="utf-8"))


def duracao_total(roteiro: dict) -> float:
    return sum(float(c.get("duracao", 0)) for c in roteiro.get("cenas", []))


def validar(roteiro: dict, base: Path) -> tuple[list[str], list[str]]:
    """Devolve (erros, avisos). Erro impede a geração."""
    erros, avisos = [], []
    if roteiro.get("formato", "vertical") not in FORMATOS:
        erros.append(f"formato inválido: use um de {', '.join(FORMATOS)}")
    cenas = roteiro.get("cenas") or []
    if not cenas:
        return erros + ["o roteiro não tem cenas"], avisos
    for campo in ("logo", "narracao", "trilha"):
        if roteiro.get(campo) and not (base / roteiro[campo]).is_file():
            erros.append(f"{campo}: arquivo não encontrado ({roteiro[campo]})")
    if roteiro.get("trilha") and not roteiro.get("licenca_trilha"):
        erros.append("trilha sem licenca_trilha: informe de onde veio e se permite uso comercial")
    for n, cena in enumerate(cenas, 1):
        onde = f"cena {n}"
        dur = float(cena.get("duracao", 0))
        if dur <= 0:
            erros.append(f"{onde}: duracao precisa ser maior que zero")
            continue
        if cena.get("imagem") and cena.get("video"):
            erros.append(f"{onde}: use imagem ou video, não os dois")
        for campo in ("imagem", "video"):
            if cena.get(campo) and not (base / cena[campo]).is_file():
                erros.append(f"{onde}: {campo} não encontrado ({cena[campo]})")
        if cena.get("movimento", "aproximar") not in MOVIMENTOS:
            erros.append(f"{onde}: movimento inválido; use um de {', '.join(MOVIMENTOS)}")
        visual = cena.get("imagem") or cena.get("video")
        if visual and cena.get("material") not in ("real", "ilustrativo"):
            erros.append(f'{onde}: diga em "material" se a imagem é "real" ou "ilustrativo"')
        if cena.get("enquadre", "cobrir") not in ENQUADRES:
            erros.append(f"{onde}: enquadre inválido; use um de {', '.join(ENQUADRES)}")
        escrito = " ".join(str(cena.get(c, "")) for c in (*CAMPOS_TEXTO, "fala"))
        if "PENDENTE" in escrito or re.search(r"[{}]", escrito):
            erros.append(f"{onde}: ainda tem campo PENDENTE ou entre chaves")
        if re.search(r"\d", escrito):
            origem = str(cena.get("origem", ""))
            if not any(o in origem for o in ORIGENS):
                erros.append(f"{onde}: tem número sem origem; preencha com {', '.join(ORIGENS)}")
        na_tela = sum(len(str(cena.get(c, ""))) for c in CAMPOS_TEXTO)
        if na_tela / dur > LEITURA:
            avisos.append(f"{onde}: {na_tela} caracteres em {dur:g}s; difícil de ler")
    if not any(cenas[0].get(c) for c in CAMPOS_TEXTO):
        avisos.append("cena 1 sem texto: quem vê sem som pode não entender o gancho")
    if float(cenas[0].get("duracao", 0)) > 3:
        avisos.append("cena 1 passa de 3s: o gancho precisa ser mais curto")
    total = duracao_total(roteiro)
    if total >= DURACAO_MAXIMA:
        erros.append(f"duração de {total:g}s; anúncio em Reels precisa ter menos de {DURACAO_MAXIMA}s")
    return erros, avisos


def legendas_srt(roteiro: dict) -> str:
    """Arquivo de legenda com as falas, no tempo de cada cena."""
    def tempo(s: float) -> str:
        ms = round(s * 1000)
        return f"{ms // 3600000:02}:{ms // 60000 % 60:02}:{ms // 1000 % 60:02},{ms % 1000:03}"
    blocos, inicio = [], 0.0
    for cena in roteiro["cenas"]:
        fim = inicio + float(cena["duracao"])
        if cena.get("fala"):
            blocos.append(f"{len(blocos) + 1}\n{tempo(inicio)} --> {tempo(fim)}\n{cena['fala']}\n")
        inicio = fim
    return "\n".join(blocos)


# ---------------------------------------------------------------- desenho
def suave(x: float) -> float:
    x = min(1.0, max(0.0, x))
    return 1 - (1 - x) ** 3


def achar_ffmpeg() -> str:
    exe = shutil.which("ffmpeg")
    if exe:
        return exe
    try:
        import imageio_ffmpeg
        return imageio_ffmpeg.get_ffmpeg_exe()
    except ImportError:
        sys.exit("ffmpeg não encontrado. Rode: python -m pip install imageio-ffmpeg")


class Pintor:
    def __init__(self, roteiro: dict, base: Path, escala: float = 1.0, guias: bool = False):
        try:
            from PIL import Image, ImageDraw, ImageFont, ImageOps
        except ImportError:
            sys.exit("Pillow não encontrado. Rode: python -m pip install pillow")
        self.Image, self.ImageDraw, self.ImageFont, self.ImageOps = Image, ImageDraw, ImageFont, ImageOps
        larg, alt, topo, fundo, lado = FORMATOS[roteiro.get("formato", "vertical")]
        self.w, self.h = int(larg * escala) // 2 * 2, int(alt * escala) // 2 * 2
        self.e = self.w / 1080
        self.zona = (round(self.w * lado), round(self.h * topo),
                     round(self.w * (1 - lado)), round(self.h * (1 - fundo)))
        self.cor = {**CORES, **roteiro.get("cores", {})}
        self.guias, self.base, self.roteiro = guias, base, roteiro
        self.logo = self._abrir(roteiro["logo"]).convert("RGBA") if roteiro.get("logo") else None
        self.sombra = self._sombra()
        self.problemas: list[str] = []

    def _abrir(self, nome: str):
        return self.ImageOps.exif_transpose(self.Image.open(self.base / nome))

    def _fonte(self, nome: str, tamanho: float):
        return self.ImageFont.truetype(str(FONTES / nome), max(8, round(tamanho)))

    def _sombra(self):
        """Escurece topo e base para o texto ter contraste sobre qualquer foto."""
        coluna = self.Image.new("L", (1, self.h))
        for y in range(self.h):
            p = y / self.h
            topo = 0.84 * (1 - min(1, max(0, (p - 0.24) / 0.20)))
            base = 0.45 * min(1, max(0, (p - 0.62) / 0.30))
            coluna.putpixel((0, y), int(255 * max(topo, base)))
        capa = self.Image.new("RGBA", (self.w, self.h), self.cor["fundo"])
        capa.putalpha(coluna.resize((self.w, self.h)))
        return capa

    # fundo da cena -------------------------------------------------
    def fundo(self, cena: dict, foto, p: float):
        if foto is None:
            return self.Image.new("RGB", (self.w, self.h), self.cor["fundo"])
        mov = cena.get("movimento", "aproximar")
        zoom = {"aproximar": 1 + 0.12 * p, "afastar": 1.12 - 0.12 * p}.get(mov, 1.10 if mov != "parado" else 1)
        fx, fy = cena.get("foco", [0.5, 0.5])
        if mov == "subir":
            fy = fy + 0.5 * (0.5 - p) * 0.2
        elif mov == "descer":
            fy = fy - 0.5 * (0.5 - p) * 0.2
        if cena.get("enquadre") == "inteiro":
            return self._inteiro(cena, foto, zoom)
        lado = min(foto.width / self.w, foto.height / self.h) / zoom
        cw, ch = self.w * lado, self.h * lado
        x = min(max(fx * foto.width - cw / 2, 0), foto.width - cw)
        y = min(max(fy * foto.height - ch / 2, 0), foto.height - ch)
        return foto.transform((self.w, self.h), self.Image.Transform.AFFINE,
                              (lado, 0, x, 0, lado, y), self.Image.Resampling.BICUBIC)

    def _inteiro(self, cena: dict, foto, zoom: float):
        """Foto deitada ou quadrada: mostra o produto inteiro e funde as bordas com o fundo."""
        larg = self.w * float(cena.get("tamanho", 1.3))
        fx, fy = cena.get("foco", [0.5, 0.5])
        cx, cy = self.w / 2, self.h * 0.52  # ponto do quadro onde fica o foco
        k = foto.width / larg / zoom
        matriz = (k, 0, fx * foto.width - cx * k, 0, k, fy * foto.height - cy * k)
        if getattr(self, "_mascara_de", None) is not foto:
            borda = round(foto.height * 0.16)
            coluna = self.Image.new("L", (1, foto.height), 255)
            for i in range(borda):
                v = round(255 * (i / borda) ** 1.5)
                coluna.putpixel((0, i), v)
                coluna.putpixel((0, foto.height - 1 - i), v)
            self._mascara, self._mascara_de = coluna.resize(foto.size), foto
        afim, bic = self.Image.Transform.AFFINE, self.Image.Resampling.BICUBIC
        quadro = self.Image.new("RGB", (self.w, self.h), self.cor["fundo"])
        quadro.paste(foto.transform(quadro.size, afim, matriz, bic), (0, 0),
                     self._mascara.transform(quadro.size, afim, matriz, bic))
        return quadro

    def preparar_foto(self, cena: dict):
        if not cena.get("imagem"):
            return None
        foto = self._abrir(cena["imagem"]).convert("RGB")
        inteiro = cena.get("enquadre") == "inteiro"
        nitidez = (foto.width / (self.w * float(cena.get("tamanho", 1.3))) if inteiro
                   else min(foto.width / self.w, foto.height / self.h))
        if nitidez < 0.6:
            self.problemas.append(f"{cena['imagem']} tem só {foto.width}x{foto.height}: vai ficar borrada")
        # Reduz fotos grandes uma vez, para o movimento não tremer nem serrilhar.
        razao = max(self.w * 1.3 / foto.width, self.h * 1.3 / foto.height)
        if razao < 1:
            foto = foto.resize((round(foto.width * razao), round(foto.height * razao)),
                               self.Image.Resampling.LANCZOS)
        return foto

    # texto ---------------------------------------------------------
    def _quebrar(self, texto: str, fonte, largura: float) -> list[str]:
        linhas = []
        for paragrafo in texto.split("\n"):
            atual = ""
            for palavra in paragrafo.split():
                teste = f"{atual} {palavra}".strip()
                if atual and fonte.getlength(teste) > largura:
                    linhas.append(atual)
                    atual = palavra
                else:
                    atual = teste
            linhas.append(atual)
        return linhas

    def _ajustar(self, texto: str, nome: str, tamanho: float, largura: float, max_linhas: int):
        while True:
            fonte = self._fonte(nome, tamanho)
            linhas = self._quebrar(texto, fonte, largura)
            cabe = len(linhas) <= max_linhas and all(fonte.getlength(li) <= largura for li in linhas)
            if cabe or tamanho < 24 * self.e:
                return fonte, linhas
            tamanho *= 0.94

    def montar_texto(self, cena: dict) -> list[dict]:
        """Calcula os blocos de texto da cena, sempre dentro da zona segura."""
        x0, y0, x1, y1 = self.zona
        largura, e, blocos = x1 - x0, self.e, []
        final = not (cena.get("imagem") or cena.get("video"))
        y = y0 + 24 * e
        if final and self.logo is not None:
            lado = 300 * e
            marca = self.logo.copy()
            marca.thumbnail((lado * 1.6, lado))
            blocos.append({"img": marca, "x": x0 + (largura - marca.width) / 2, "y": y})
            y += marca.height + 40 * e
        itens = (("etiqueta", "Barlow-SemiBold.ttf", 40, 1, "destaque"),
                 ("titulo", "Anton-Regular.ttf", 132, 3, "texto"),
                 ("texto", "Barlow-SemiBold.ttf", 52, 4, "texto"),
                 ("destaque", "Anton-Regular.ttf", 84, 1, "texto_destaque"))
        for campo, nome, tamanho, max_linhas, cor in itens:
            if not cena.get(campo):
                continue
            texto = str(cena[campo])
            if campo in ("titulo", "etiqueta"):
                texto = texto.upper()
            folga = 60 * e if campo == "destaque" else 0
            fonte, linhas = self._ajustar(texto, nome, tamanho * e, largura - folga, max_linhas)
            # A Anton tem métrica alta demais: entrelinha e linha de base definidas aqui.
            anton = nome.startswith("Anton")
            altura = fonte.size * 1.24 if anton else sum(fonte.getmetrics()) * 1.08
            linha_base = fonte.size * 1.05 if anton else None
            if campo == "destaque":
                y += 16 * e
            for linha in linhas:
                lw = fonte.getlength(linha)
                x = x0 + (largura - lw) / 2 if final else x0 + folga / 2
                blocos.append({"txt": linha, "fonte": fonte, "x": x, "y": y, "w": lw, "h": altura,
                               "cor": self.cor[cor], "placa": campo == "destaque", "base": linha_base})
                y += altura
            y += 14 * e
        limite = y1
        if cena.get("fala") and self.roteiro.get("legenda_na_tela", True):
            fonte, linhas = self._ajustar(cena["fala"], "Barlow-SemiBold.ttf", 44 * e, largura - 40 * e, 3)
            altura = sum(fonte.getmetrics()) * 1.1
            limite = y1 - altura * len(linhas) - 24 * e
            for i, linha in enumerate(linhas):
                lw = fonte.getlength(linha)
                blocos.append({"txt": linha, "fonte": fonte, "x": x0 + (largura - lw) / 2,
                               "y": limite + 12 * e + i * altura, "w": lw, "h": altura,
                               "cor": self.cor["texto"], "legenda": True})
        if cena.get("material") == "ilustrativo":
            fonte = self._fonte("Barlow-SemiBold.ttf", 30 * e)
            altura = sum(fonte.getmetrics())
            limite -= altura + 8 * e
            blocos.append({"txt": "Imagem ilustrativa", "fonte": fonte, "x": x0, "y": limite,
                           "w": fonte.getlength("Imagem ilustrativa"), "h": altura,
                           "cor": self.cor["texto"], "legenda": True})
        if y > limite:
            self.problemas.append(f"texto não cabe na zona segura: {cena.get('titulo') or cena.get('texto')}")
        return blocos

    def desenhar(self, quadro, blocos: list[dict], t: float):
        capa = self.Image.new("RGBA", quadro.size, (0, 0, 0, 0))
        ordem = 0
        for b in blocos:
            atraso = 0 if b.get("legenda") else ordem * 0.09
            ordem += 0 if b.get("legenda") else 1
            p = suave((t - atraso) / ENTRADA)
            if p <= 0:
                continue
            x, y = b["x"], b["y"] + (0 if b.get("legenda") else (1 - p) * 60 * self.e)
            camada = self.Image.new("RGBA", quadro.size, (0, 0, 0, 0))
            if "img" in b:
                camada.paste(b["img"], (round(x), round(y)), b["img"])
            else:
                d = self.ImageDraw.Draw(camada)
                if b.get("placa"):
                    f = 30 * self.e
                    d.rounded_rectangle((x - f, y, x - f + (b["w"] + 2 * f) * p, y + b["h"]),
                                        radius=14 * self.e, fill=self.cor["destaque"])
                if b.get("legenda"):
                    f = min(18 * self.e, x - self.zona[0]) if x > self.zona[0] else 0
                    d.rectangle((x - f, y, x + b["w"] + f, y + b["h"]), fill=self.cor["fundo"])
                if b.get("base"):
                    d.text((x, y + b["base"]), b["txt"], font=b["fonte"], fill=b["cor"], anchor="ls")
                else:
                    d.text((x, y), b["txt"], font=b["fonte"], fill=b["cor"])
            if p < 1:
                camada.putalpha(camada.getchannel("A").point(lambda a, p=p: int(a * p)))
            capa = self.Image.alpha_composite(capa, camada)
        quadro.paste(capa, (0, 0), capa)

    def compor(self, cena: dict, foto, blocos: list[dict], t: float):
        quadro = self.fundo(cena, foto, min(1, t / float(cena["duracao"])))
        if foto is not None:
            quadro.paste(self.sombra, (0, 0), self.sombra)
        self.desenhar(quadro, blocos, t)
        if self.guias:
            self.ImageDraw.Draw(quadro).rectangle(self.zona, outline="#00FFFF", width=3)
        return quadro


def quadros_do_clipe(ffmpeg: str, caminho: Path, pintor: Pintor, fps: int, inicio: float):
    """Lê um clipe gravado, cortado para preencher o quadro."""
    w, h = pintor.w, pintor.h
    filtro = f"scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},fps={fps}"
    proc = subprocess.Popen(
        [ffmpeg, "-v", "error", "-ss", str(inicio), "-i", str(caminho), "-an", "-vf", filtro,
         "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    try:
        while True:
            dados = proc.stdout.read(w * h * 3)
            if len(dados) < w * h * 3:
                return
            yield pintor.Image.frombytes("RGB", (w, h), dados)
    finally:
        proc.stdout.close()
        proc.kill()
        proc.wait()


def todos_os_quadros(roteiro: dict, pintor: Pintor, ffmpeg: str, fps: int):
    acumulado, feitos = 0.0, 0
    for cena in roteiro["cenas"]:
        acumulado += float(cena["duracao"])
        total = round(acumulado * fps) - feitos  # sem erro de arredondamento entre cenas
        feitos += total
        blocos, foto = pintor.montar_texto(cena), pintor.preparar_foto(cena)
        clipe, ultimo = None, None
        if cena.get("video"):
            clipe = quadros_do_clipe(ffmpeg, pintor.base / cena["video"], pintor, fps, float(cena.get("inicio", 0)))
        for i in range(total):
            if clipe is not None:
                novo = next(clipe, None)
                if novo is None and ultimo is None:
                    sys.exit(f"não consegui ler o clipe {cena['video']}")
                if novo is None and "curto" not in cena:
                    cena["curto"] = True
                    pintor.problemas.append(f"{cena['video']} é mais curto que a cena: o último quadro congela")
                ultimo = novo or ultimo
                yield pintor.compor({**cena, "movimento": "parado"}, ultimo, blocos, i / fps)
            else:
                yield pintor.compor(cena, foto, blocos, i / fps)
        if clipe is not None:
            clipe.close()


def comando_final(ffmpeg: str, roteiro: dict, base: Path, pintor: Pintor, fps: int, saida: Path) -> list[str]:
    total = duracao_total(roteiro)
    cmd = [ffmpeg, "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
           "-s", f"{pintor.w}x{pintor.h}", "-r", str(fps), "-i", "-"]
    voz, trilha = roteiro.get("narracao"), roteiro.get("trilha")
    if voz:
        cmd += ["-i", str(base / voz)]
    if trilha:
        cmd += ["-stream_loop", "-1", "-i", str(base / trilha)]
    if not voz and not trilha:
        cmd += ["-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo"]
    norma = "loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000"
    atraso = round(float(roteiro.get("narracao_inicio", 0)) * 1000)
    if voz and trilha:
        filtro = (f"[1:a]adelay={atraso}:all=1,apad,asplit=2[v][k];[2:a]volume=0.35[m];"
                  f"[m][k]sidechaincompress=threshold=0.03:ratio=8:release=400[b];"
                  f"[v][b]amix=inputs=2:duration=longest:normalize=0,{norma}[a]")
    elif voz:
        filtro = f"[1:a]adelay={atraso}:all=1,apad,{norma}[a]"
    elif trilha:
        filtro = f"[1:a]afade=t=out:st={max(0, total - 0.8)}:d=0.8,{norma}[a]"
    else:
        filtro = "[1:a]anull[a]"
    return cmd + ["-filter_complex", filtro, "-map", "0:v", "-map", "[a]", "-t", str(total),
                  "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
                  "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
                  "-vf", "scale=out_color_matrix=bt709:out_range=tv",
                  "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(saida)]


def main() -> int:
    for fluxo in (sys.stdout, sys.stderr):
        if hasattr(fluxo, "reconfigure"):
            fluxo.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description="Gera vídeo curto a partir de um roteiro JSON.")
    ap.add_argument("roteiro", type=Path)
    ap.add_argument("--saida", type=Path)
    ap.add_argument("--quadros", type=Path, help="pasta para um PNG por cena")
    ap.add_argument("--checar", action="store_true")
    ap.add_argument("--guias", action="store_true")
    ap.add_argument("--rascunho", action="store_true")
    a = ap.parse_args()

    base = a.roteiro.resolve().parent
    roteiro = carregar(a.roteiro)
    erros, avisos = validar(roteiro, base)
    for texto in avisos:
        print(f"AVISO: {texto}")
    for texto in erros:
        print(f"ERRO: {texto}")
    if erros:
        return 1
    print(f"Roteiro válido: {len(roteiro['cenas'])} cenas, {duracao_total(roteiro):g}s")
    if a.checar:
        return 0
    if not a.saida and not a.quadros:
        ap.error("informe --saida, --quadros ou --checar")

    ffmpeg, fps = achar_ffmpeg(), int(roteiro.get("fps", 30))
    pintor = Pintor(roteiro, base, 0.5 if a.rascunho else 1.0, a.guias)
    if a.quadros:
        a.quadros.mkdir(parents=True, exist_ok=True)
        for n, cena in enumerate(roteiro["cenas"], 1):
            foto = pintor.preparar_foto(cena)
            if cena.get("video"):
                clipe = quadros_do_clipe(ffmpeg, base / cena["video"], pintor, fps, float(cena.get("inicio", 0)))
                foto = next(clipe, None)
                clipe.close()
            quadro = pintor.compor(cena, foto, pintor.montar_texto(cena), float(cena["duracao"]))
            quadro.save(a.quadros / f"cena-{n:02}.png")
    if a.saida:
        a.saida.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryFile() as log:
            proc = subprocess.Popen(comando_final(ffmpeg, roteiro, base, pintor, fps, a.saida),
                                    stdin=subprocess.PIPE, stderr=log)
            try:
                for quadro in todos_os_quadros(roteiro, pintor, ffmpeg, fps):
                    proc.stdin.write(quadro.tobytes())
                proc.stdin.close()
            except BrokenPipeError:
                pass
            if proc.wait() != 0:
                log.seek(0)
                print("ERRO do ffmpeg:", log.read().decode("utf-8", "replace"))
                return 1
        srt = legendas_srt(roteiro)
        if srt:
            a.saida.with_suffix(".srt").write_text(srt, encoding="utf-8")
        print(f"Vídeo gerado: {a.saida}")
    for texto in dict.fromkeys(pintor.problemas):
        print(f"AVISO: {texto}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
