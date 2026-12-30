"""Testes do quadro_cursos.py. Rodar: python -m unittest discover -s scripts/curadoria"""

import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import quadro_cursos
import quadro_kanban

PLANO = """---
title: Plano
---
## Prioridades

| | Curso | O que sai dele |
| --- | --- | --- |
| **Agora** | [[Designer\\|IA Designer]] (2 cursos) | Site leve |
| **Depois 1** | [LangChain](https://x.y/langchain/) | Agente |
| **Depois 2** | FastAPI | API |
| **Em paralelo** | [English](https://x.y/en) | Vídeo |

## Outra parte

| **Agora** | não é prioridade | x |
"""


def nota(status: str, titulo: str, feitas: str = "", total: str = "", fim: str = "") -> str:
    return f"---\ntitle: {titulo}\nstatus: {status}\naulas-feitas: {feitas}\naulas-total: {total}\nfinished: {fim}\n---\ntexto\nstatus: falso\n"


class QuadroCursosTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.site = Path(tmp.name)
        self.privado = self.site / "content" / "private" / "claude"
        self.escrever("content/private/claude/carreira/Plano de carreira.md", PLANO)
        self.escrever("content/Formacao/a/Designer.md", nota("🏗️ em progresso", "Formação IA Designer", "1", "9"))
        self.escrever("content/Formacao/a/JS.md", nota("⏸️ Pausado", "JavaScript", "10", "18"))
        self.escrever("content/Formacao/a/Power.md", nota("⏸️ Pausado", "Power BI", "7", "45"))
        self.escrever("content/Formacao/a/SP.md", nota("🛑 Encerrado", "SPTech", "9", "15"))
        for i in range(7):
            self.escrever(f"content/Formacao/b/F{i}.md", nota("✅ Concluído", f"Feito {i}", fim=f"202{i}-01-01"))
        self.escrever("content/Formacao/a/index.md", "---\ntitle: Pasta\n---\n")

    def escrever(self, caminho: str, texto: str) -> None:
        f = self.site / caminho
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(texto, encoding="utf-8")

    def colunas(self) -> dict[str, str]:
        texto = quadro_cursos.montar(self.privado, self.site)
        partes = texto.split("%% kanban:settings")[0].split("\n## ")[1:]
        return {p.split("\n", 1)[0]: p.split("\n", 1)[1] for p in partes}

    def test_prioridades_vem_so_da_tabela_do_plano(self):
        c = self.colunas()
        self.assertIn("[[Designer|IA Designer]] (2 cursos)", c["Agora (1)"])
        self.assertEqual(c["Agora (1)"].count("- [ ]"), 1)
        self.assertEqual(c["Depois (3)"].count("- [ ]"), 2)
        self.assertLess(c["Depois (3)"].index("LangChain"), c["Depois (3)"].index("FastAPI"))
        self.assertIn("[English](https://x.y/en)", c["Em paralelo"])

    def test_rotulo_com_complemento_entra_na_coluna(self):
        self.escrever("content/private/claude/carreira/Plano de carreira.md", PLANO.replace("**Depois 2**", "**Depois, em março**"))
        self.assertIn("FastAPI", self.colunas()["Depois (3)"])

    def test_linha_com_rotulo_desconhecido_gera_aviso(self):
        self.escrever("content/private/claude/carreira/Plano de carreira.md", PLANO.replace("**Depois 2**", "**Fevereiro e março**"))
        erros = io.StringIO()
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(erros):
            self.assertTrue(quadro_cursos.gravar(self.privado, self.site))
        self.assertIn("Fevereiro e março", erros.getvalue())
        self.assertIn("FastAPI", erros.getvalue())

    def test_tabela_certa_nao_gera_aviso(self):
        erros = io.StringIO()
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(erros):
            quadro_cursos.gravar(self.privado, self.site)
        self.assertEqual(erros.getvalue(), "")

    def test_curso_com_nota_mostra_o_progresso(self):
        self.assertIn("1 de 9", self.colunas()["Agora (1)"])

    def test_pausados_do_mais_perto_do_fim_ao_mais_longe(self):
        p = self.colunas()["Pausados"]
        self.assertIn("[[JS|JavaScript]] · 10 de 18", p)
        self.assertLess(p.index("JavaScript"), p.index("Power BI"))
        self.assertNotIn("SPTech", p)

    def test_titulo_igual_ao_arquivo_nao_se_repete(self):
        self.escrever("content/Formacao/a/Python.md", nota("⏸️ Pausado", "Python"))
        self.assertIn("- [ ] [[Python]]\n", self.colunas()["Pausados"])

    def test_prontos_mostra_os_ultimos_e_o_total(self):
        p = self.colunas()["Pronto"]
        self.assertIn("Feito 6", p)
        self.assertNotIn("Feito 1", p)
        self.assertIn("7 no total", p)

    def test_decisao_sem_marca_vai_para_decidir(self):
        self.escrever("content/private/claude/carreira/diario/2026-12-23.md",
                      "### 1. Reduzir\n\n- [x] sim · [ ] não\n\n### 2. Um inglês só\n\ntexto\n\n- [ ] este · [ ] aquele\n")
        d = self.colunas()["Decidir (3)"]
        self.assertIn("**Um inglês só** · [[carreira/diario/2026-12-23|relatório]]", d)
        self.assertNotIn("Reduzir", d)

    def test_sem_plano_avisa_e_nao_escreve(self):
        (self.privado / "carreira" / "Plano de carreira.md").unlink()
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertFalse(quadro_cursos.gravar(self.privado, self.site))
        self.assertFalse((self.privado / "scrum" / "Kanban cursos.md").exists())

    def test_quadro_das_filas_atualiza_tambem_o_dos_cursos(self):
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(quadro_kanban.main(["--privado", str(self.privado), "--site", str(self.site)]), 0)
        self.assertTrue((self.privado / "scrum" / "Kanban cursos.md").exists())


if __name__ == "__main__":
    unittest.main()
