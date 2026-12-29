"""Testes da Skill motion-video. A validação usa só a biblioteca padrão; gerar o vídeo exige Pillow e ffmpeg."""
from __future__ import annotations

import importlib.util
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from test_phase1 import frontmatter

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / ".claude/skills/motion-video"
SCRIPT = SKILL / "scripts/gerar_video.py"
spec = importlib.util.spec_from_file_location("gerar_video", SCRIPT)
gv = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gv)
TEM_PILLOW = importlib.util.find_spec("PIL") is not None
TEM_FFMPEG = shutil.which("ffmpeg") is not None


class RoteiroTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        (self.tmp / "foto.jpg").write_bytes(b"x")

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def erros(self, cena=None, **geral):
        base = {"duracao": 2, "titulo": "Olá"}
        return " | ".join(gv.validar({"cenas": [{**base, **(cena or {})}], **geral}, self.tmp)[0])

    def test_roteiro_simples_passa(self):
        self.assertEqual(self.erros(), "")

    def test_numero_exige_origem(self):
        self.assertIn("sem origem", self.erros({"destaque": "R$ 10,00"}))
        self.assertIn("sem origem", self.erros({"destaque": "R$ 10,00", "origem": "HIPÓTESE"}))
        self.assertEqual(self.erros({"destaque": "R$ 10,00", "origem": "PÚBLICO · site · 2026-12-29"}), "")

    def test_campo_pendente_barra(self):
        self.assertIn("PENDENTE", self.erros({"texto": "{bairros}"}))
        self.assertIn("PENDENTE", self.erros({"fala": "PENDENTE"}))

    def test_imagem_precisa_de_classificacao(self):
        self.assertIn("material", self.erros({"imagem": "foto.jpg"}))
        self.assertEqual(self.erros({"imagem": "foto.jpg", "material": "real"}), "")

    @unittest.skipUnless(TEM_PILLOW, "Pillow não instalado")
    def test_ilustrativo_ganha_aviso_na_tela(self):
        pintor = gv.Pintor({}, self.tmp)
        cena = {"duracao": 2, "titulo": "Olá", "imagem": "foto.jpg", "material": "ilustrativo"}
        self.assertIn("Imagem ilustrativa", [b["txt"] for b in pintor.montar_texto(cena)])
        self.assertNotIn("Imagem ilustrativa", [b["txt"] for b in pintor.montar_texto({**cena, "material": "real"})])

    def test_trilha_precisa_de_licenca(self):
        self.assertIn("licenca_trilha", self.erros(trilha="foto.jpg"))
        self.assertEqual(self.erros(trilha="foto.jpg", licenca_trilha="própria"), "")

    def test_arquivo_ausente_e_duracao(self):
        self.assertIn("não encontrado", self.erros({"imagem": "nada.jpg", "material": "real"}))
        self.assertIn("menos de 90s", self.erros({"duracao": 90}))

    def test_legenda_no_tempo_da_cena(self):
        srt = gv.legendas_srt({"cenas": [{"duracao": 1.5}, {"duracao": 2, "fala": "Oi"}]})
        self.assertEqual(srt, "1\n00:00:01,500 --> 00:00:03,500\nOi\n")

    @unittest.skipUnless(TEM_PILLOW, "Pillow não instalado")
    def test_texto_fica_na_zona_segura(self):
        cena = {"duracao": 5, "etiqueta": "Etiqueta", "titulo": "Um título comprido que ocupa três linhas",
                "texto": "Texto de apoio com alguns detalhes do produto", "destaque": "R$ 10,00", "fala": "Fala curta."}
        for formato in gv.FORMATOS:
            with self.subTest(formato=formato):
                pintor = gv.Pintor({"formato": formato}, self.tmp)
                x0, y0, x1, y1 = pintor.zona
                for b in pintor.montar_texto(cena):
                    self.assertTrue(x0 <= b["x"] and b["x"] + b["w"] <= x1 + 1, b["txt"])
                    self.assertTrue(y0 <= b["y"] and b["y"] + b["h"] <= y1 + 1, b["txt"])
                self.assertEqual(pintor.problemas, [])

    @unittest.skipUnless(TEM_PILLOW and TEM_FFMPEG, "Pillow ou ffmpeg não instalado")
    def test_gera_mp4(self):
        roteiro = self.tmp / "roteiro.json"
        roteiro.write_text(json.dumps({"fps": 10, "cenas": [{"duracao": 0.5, "titulo": "Olá", "fala": "Oi"}]}),
                           encoding="utf-8")
        saida = self.tmp / "v.mp4"
        r = subprocess.run([sys.executable, str(SCRIPT), str(roteiro), "--saida", str(saida), "--rascunho"],
                           capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertGreater(saida.stat().st_size, 1000)
        self.assertTrue(saida.with_suffix(".srt").is_file())


class SkillTest(unittest.TestCase):
    def test_criativo_carrega_e_orquestrador_encaminha(self):
        self.assertIn("motion-video", frontmatter(ROOT / ".claude/agents/creative-specialist.md")["skills"])
        self.assertIn("skills/motion-video/SKILL.md",
                      (ROOT / ".claude/agents/growth-orchestrator.md").read_text(encoding="utf-8"))

    def test_fontes_com_licenca(self):
        for nome in ("Anton", "Barlow"):
            self.assertTrue(list((SKILL / "fontes").glob(f"{nome}-*.ttf")))
            self.assertIn("OPEN FONT LICENSE", (SKILL / "fontes" / f"{nome}-OFL.txt").read_text(encoding="utf-8").upper())

    def test_nao_cita_cliente(self):
        for path in [SKILL / "SKILL.md", SKILL / "referencias/roteiro.md", SCRIPT]:
            texto = path.read_text(encoding="utf-8").lower()
            for termo in ("entre irmãos", "entre-irmaos", "vila itaim"):
                self.assertNotIn(termo, texto)


if __name__ == "__main__":
    unittest.main(verbosity=2)
