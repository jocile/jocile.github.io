"""Testes do padronizar_tags.py. Rodar: python -m unittest discover -s scripts/curadoria"""
import tempfile
import unittest
from pathlib import Path

from padronizar_tags import assunto_que_falta, listar, nova_tag, padronizar, pode_gravar


class NovaTag(unittest.TestCase):
    def test_grafia_e_hierarquia(self):
        for velha, nova in {
            "Lógica": "logica",
            "Bíblia/Apocalipse": "biblia/apocalipse",
            "programador/Python/POO": "python/poo",
            "programador/python/poo /": "python/poo",
            "programador/desafios": "programacao/desafios",
            "sqlite": "banco-de-dados/sqlite",
            "python/flask": "python/flask",
        }.items():
            self.assertEqual(nova_tag(velha), nova)

    def test_prefixo_so_vale_em_segmento_inteiro(self):
        self.assertEqual(nova_tag("programador-sistemas/aulas/uc1"), "programador-sistemas/aulas/uc1")

    def test_lixo_sai(self):
        self.assertIsNone(nova_tag("fff88f"))

    def test_rodar_de_novo_nao_muda(self):
        for t in ("css", "projeto", "programador", "sql", "Exercício"):
            self.assertEqual(nova_tag(nova_tag(t)), nova_tag(t))


class Padronizar(unittest.TestCase):
    def test_lista_mantem_o_resto_e_junta_repetidas(self):
        texto = "---\ntitle: A\ntags:\n  - Python\n  - programador/python\n  - lógica\ndraft: false\n---\nCorpo\n"
        novo, _ = padronizar(texto)
        self.assertEqual(novo, "---\ntitle: A\ntags:\n  - python\n  - logica\ndraft: false\n---\nCorpo\n")

    def test_lista_sem_recuo_e_crlf(self):
        novo, _ = padronizar("---\r\ntags:\r\n- css\r\n---\r\nx\r\n")
        self.assertEqual(novo, "---\r\ntags:\r\n- webdesign/css\r\n---\r\nx\r\n")

    def test_arquivo_com_bom(self):
        self.assertEqual(padronizar("\ufeff---\ntags:\n- Lógica \n---\nx\n")[0],
                         "\ufeff---\ntags:\n- logica\n---\nx\n")

    def test_linha_unica(self):
        self.assertEqual(padronizar("---\ntags: [excalidraw, Lógica]\n---\n")[0],
                         "---\ntags: [excalidraw, logica]\n---\n")

    def test_so_maiuscula_fica_como_esta(self):
        texto = "---\ntags:\n  - Python\n---\n"
        self.assertEqual(padronizar(texto), (texto, []))

    def test_corpo_troca_so_tag_hierarquica_fora_de_codigo(self):
        texto = ("---\ntitle: A\n---\n#programador/Python\n#programador #fff88f\n"
                 "```python\n#programador/python\n```\n[x](https://a.b/#programador/python)\n")
        self.assertEqual(padronizar(texto)[0], texto.replace("#programador/Python", "#python"))

    def test_sem_frontmatter_ou_sem_tags(self):
        for texto in ("# Título\n", "---\ntitle: A\n---\n", "---\ntags:\n---\n", "---\ntags:\n  -\n---\n"):
            self.assertEqual(padronizar(texto), (texto, []))


class AssuntoQueFalta(unittest.TestCase):
    COM = "---\ntags:\n  - Python/POO\n---\n"
    SEM = "---\ntags: [excalidraw]\n---\n"

    def test_avisa_na_nota_e_no_rascunho(self):
        for base in ("content", "content/private/claude/curadoria/rascunhos"):
            self.assertEqual(assunto_que_falta(f"{base}/notas/Python/poo/A.md", self.SEM), "python")
            self.assertIsNone(assunto_que_falta(f"{base}/notas/Python/poo/A.md", self.COM))

    def test_nota_sem_tags(self):
        self.assertEqual(assunto_que_falta("content/teologia/A.md", "Texto\n"), "teologia")

    def test_ficam_de_fora(self):
        for nome in ("notas/Python/index.md", "notas/Python/A.excalidraw.md", "notas/git/A.md",
                     "notas/Python/banco de dados/Consultas SQL.md"):
            self.assertIsNone(assunto_que_falta(f"content/{nome}", self.SEM))


class Pastas(unittest.TestCase):
    def test_le_private_e_pula_gemini_scribe(self):
        with tempfile.TemporaryDirectory() as t:
            for nome in ("notas/A.md", "private/B.md", "gemini-scribe/C.md", ".trash/D.md"):
                (Path(t) / nome).parent.mkdir()
                (Path(t) / nome).write_text("x", encoding="utf8")
            self.assertEqual([n.name for n in listar([Path(t)])], ["A.md", "B.md"])

    def test_so_grava_em_private_a_pedido(self):
        nota = Path("content/private/claude/A.md")
        self.assertFalse(pode_gravar(nota, []))
        self.assertFalse(pode_gravar(nota, [Path("content")]))
        self.assertTrue(pode_gravar(nota, [Path("content/private/claude")]))
        self.assertTrue(pode_gravar(Path("content/notas/A.md"), []))


if __name__ == "__main__":
    unittest.main()
