"""Testes do inventário do curador-dev.

Rodar: python -X utf8 -m unittest discover -s scripts/curadoria -p "test_*.py" -v
"""

import subprocess
import tempfile
import unittest
from pathlib import Path

from montar_fila_dev import clones_locais, links_das_notas, normalizar_repo


def no(arvore=True, entradas=(), linguagem="Python", **campos):
    """Nó no formato da consulta GraphQL."""
    base = {
        "name": "App", "isFork": False, "isPrivate": False, "description": None,
        "pushedAt": "2026-12-01T10:00:00Z", "homepageUrl": "", "licenseInfo": None,
        "primaryLanguage": {"name": linguagem} if linguagem else None,
        "repositoryTopics": {"nodes": []},
        "object": {"entries": [{"name": n, "object": {"byteSize": b}} for n, b in entradas]} if arvore else None,
    }
    return base | campos


class ComPasta(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)
        self.pasta = self.tmp / "projetos"
        self.pasta.mkdir()

    def nota(self, nome, texto):
        (self.pasta / nome).write_text(texto, encoding="utf-8")


class Leitura(ComPasta):
    def test_links_normalizados(self):
        self.nota("a.md", "[x](https://github.com/jocile/DSCatalog.git) https://github.com/jocile/calculadora/ "
                          "https://github.com/outro/x https://github.com/jocile/calculadora")
        self.assertEqual(links_das_notas(self.pasta, "jocile"), {"dscatalog": ["a.md"], "calculadora": ["a.md"]})

    def test_ponto_final_da_frase_nao_entra_no_nome(self):
        self.nota("a.md", "Veja https://github.com/jocile/jocile.github.io.")
        self.assertEqual(links_das_notas(self.pasta, "jocile"), {"jocile.github.io": ["a.md"]})

    def test_readme_com_outro_nome(self):
        self.assertEqual(normalizar_repo(no(entradas=[("src.py", 9), ("readme.TXT", 321)]))["readme_bytes"], 321)

    def test_repositorio_vazio(self):
        repo = normalizar_repo(no(arvore=False, linguagem=None))
        self.assertEqual((repo["readme_bytes"], repo["linguagem"]), (0, None))

    def test_campos_do_repositorio(self):
        repo = normalizar_repo(no(licenseInfo={"key": "mit"}, homepageUrl="https://x",
                                  repositoryTopics={"nodes": [{"topic": {"name": "poo"}}]}))
        self.assertEqual((repo["nome"], repo["push"], repo["licenca"], repo["topics"], repo["pagina"]),
                         ("App", "2026-12-01", "mit", ["poo"], "https://x"))

    def test_clone_com_pendencia(self):
        app = self.tmp / "x" / "app"
        app.mkdir(parents=True)
        subprocess.run(["git", "init", "-q", str(app)], check=True)
        subprocess.run(["git", "-C", str(app), "remote", "add", "origin", "https://github.com/jocile/App.git"], check=True)
        (app / "novo.txt").write_text("x", encoding="utf-8")
        clone = clones_locais(self.tmp, "jocile")["app"]
        self.assertEqual((clone["pendentes"], Path(clone["caminho"])), (1, app))


if __name__ == "__main__":
    unittest.main()
