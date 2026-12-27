import contextlib
import io
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import buscar_biblioteca
from buscar_biblioteca import main, procurar

LIVRO = [(1, "Sumário" + "." * 500), (2, "Deus é imutável."), (3, "Deus é imutável, mas a Escritura fala do seu arrependimento.")]


class Buscar(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name)
        for nome in ("Berkhof.pdf", "Pink.pdf", "programa.exe"):
            (self.base / nome).write_bytes(b"x")

    def rodar(self, *args, paginas=lambda pdf: iter(LIVRO)):
        saida = io.StringIO()
        with contextlib.redirect_stdout(saida), contextlib.redirect_stderr(saida), mock.patch.object(buscar_biblioteca, "paginas", paginas):
            return main([*args, "--biblioteca", str(self.base)]), saida.getvalue()

    def test_perto_exige_as_duas_na_mesma_pagina(self):
        self.assertEqual([n for n, _ in procurar(LIVRO, "imut[áa]v")[0]], [2, 3])
        self.assertEqual([n for n, _ in procurar(LIVRO, "imut[áa]v", "arrepend")[0]], [3])

    def test_sem_termo_so_lista_pdfs(self):
        self.assertEqual(self.rodar("--livros", "."), (0, "Berkhof.pdf\nPink.pdf\n"))

    def test_mostra_a_pagina_do_pdf(self):
        codigo, saida = self.rodar("--livros", "Berkhof", "--termo", "arrepend")
        self.assertEqual(codigo, 0)
        self.assertIn("p. 3 do PDF", saida)

    def test_le_a_pagina_pedida(self):
        saida = self.rodar("--livros", "Pink", "--pagina", "2")[1]
        self.assertIn("Deus é imutável.", saida)
        self.assertNotIn("arrependimento", saida)

    def test_pdf_estragado_ou_sem_texto_e_avisado(self):
        def quebrado(pdf):
            raise ValueError
        self.assertIn("não abriu", self.rodar("--livros", "Pink", "--termo", "x", paginas=quebrado)[1])
        self.assertIn("digitalizado", self.rodar("--livros", "Pink", "--termo", "x", paginas=lambda p: iter([(1, "")]))[1])


if __name__ == "__main__":
    unittest.main()
