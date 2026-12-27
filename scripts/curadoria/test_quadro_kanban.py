import contextlib
import io
import json
import subprocess
import tempfile
import unittest
from pathlib import Path

from quadro_kanban import main, montar, sem_push


def item(nome, status="pendente", **campos):
    return {"id": f"repo:{nome}", "nome": nome, "status": status, "fase": "analisar", "lote": None, **campos}


def nota(origem, status="pendente", **campos):
    return {"id": f"antigo:{origem}", "origem": origem, "status": status, "fase": "migrar-publicada", "lote": None, **campos}


def colunas(texto):
    """{título da coluna: [cartões]}"""
    saida, atual = {}, None
    for linha in texto.splitlines():
        if linha.startswith("## "):
            atual = saida.setdefault(linha[3:], [])
        elif linha.startswith("- [") and atual is not None:
            atual.append(linha[6:])
    return saida


class Quadro(unittest.TestCase):
    def test_colunas_com_limite(self):
        self.assertEqual(list(colunas(montar([], [], []))),
                         ["A fazer", "Revisar projetos (5)", "Revisar notas (5)", "Revisar teologia (5)", "Publicar", "Pronto"])

    def test_cada_status_na_sua_coluna(self):
        dia = {"lote": "2026-12-23"}
        c = colunas(montar(
            [nota("a/Espera.md", "aguardando-voce", **dia), nota("a/Feita.md", "aprovada", **dia), nota("a/Fora.md", "descartada", **dia)],
            [item("clinica", "aguardando-voce", **dia), item("com-pr", "pr-aberto", **dia), item("banco", "concluida", **dia)], []))
        self.assertEqual(len(c["Revisar projetos (5)"]), 1)
        self.assertIn("clinica", c["Revisar projetos (5)"][0])
        self.assertIn("[[curadoria-dev/diario/2026-12-23|", c["Revisar projetos (5)"][0])
        self.assertIn("Espera", c["Revisar notas (5)"][0])
        self.assertIn("com-pr", c["Publicar"][0])
        self.assertEqual(len(c["Pronto"]), 2)
        self.assertNotIn("Fora", montar([nota("a/Fora.md", "descartada", **dia)], [], []))

    def test_teologia_tem_coluna_propria_e_nao_entra_no_a_fazer(self):
        c = colunas(montar([nota("teologia/Deus/Atributos.md", "aguardando-voce", lote="2026-12-26-teologia"),
                            nota("notas/Python.md", "aguardando-voce", lote="2026-12-26"), nota("22-Teologia/Antiga.md")], [], []))
        self.assertEqual((len(c["Revisar notas (5)"]), len(c["Revisar teologia (5)"])), (1, 1))
        self.assertIn("[[curadoria/diario/2026-12-26-teologia|", c["Revisar teologia (5)"][0])
        self.assertFalse(any("Antiga" in cartao for cartao in c["A fazer"]))

    def test_a_fazer_mostra_poucos_e_o_total(self):
        notas = [nota(f"a/N{i}.md") for i in range(9)] + [nota("a/Pedida.md", fase="migrar-nao-publicada", proposta="2026-12-22")]
        projetos = [item(f"p{i}") for i in range(9)] + [item("f", fase="triagem-fork")]
        c = colunas(montar(notas, projetos, []))["A fazer"]
        self.assertEqual(len(c), 6)
        self.assertIn("p0", c[0])
        self.assertIn("Pedida", c[2])
        self.assertIn("10 projetos e 10 notas", c[-1])

    def test_pronto_mostra_os_ultimos(self):
        c = colunas(montar([nota(f"a/N{i}.md", "aprovada", lote=f"2026-12-{i + 10}") for i in range(9)], [], []))["Pronto"]
        self.assertEqual(len(c), 6)
        self.assertIn("N8", c[0])
        self.assertIn("9 no total", c[-1])

    def test_triagem_vira_um_cartao(self):
        c = colunas(montar([nota(f"a/T{i}.md", "em-triagem", lote="2026-12-23") for i in range(8)], [], []))["Revisar notas (5)"]
        self.assertEqual(len(c), 1)
        self.assertIn("8 títulos", c[0])

    def test_notas_sem_push_viram_um_cartao(self):
        c = colunas(montar([], [], ["CLT", "Colab"]))["Publicar"]
        self.assertEqual(len(c), 1)
        self.assertIn("2 notas", c[0])
        self.assertIn("CLT, Colab", c[0])

    def test_repositorio_de_outra_conta_mostra_a_conta(self):
        outro = {**item("banco", "aguardando-voce", lote="2026-12-23"), "id": "repo:profjocile/banco"}
        self.assertIn("**profjocile/banco**", colunas(montar([], [outro], []))["Revisar projetos (5)"][0])

    def test_configuracao_vai_no_rodape(self):
        texto = montar([], [], [])
        self.assertTrue(texto.startswith("---\n"))
        self.assertIn("kanban-plugin: board", texto.split("---")[1])
        rodape = texto.split("%% kanban:settings\n```\n")[1].split("\n```\n%%")[0]
        self.assertEqual(json.loads(rodape)["kanban-plugin"], "board")

    def test_nome_com_colchete_nao_quebra_o_link(self):
        c = colunas(montar([nota("a/[x] | y.md", "aguardando-voce", lote="2026-12-23")], [], []))["Revisar notas (5)"][0]
        self.assertEqual((c.count("[["), c.count("]]")), (1, 1))


class Execucao(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)

    def git(self, *args):
        subprocess.run(["git", "-C", str(self.tmp / "site"), "-c", "user.name=t", "-c", "user.email=t@t", *args], check=True, capture_output=True)

    def test_sem_push_lista_commit_local_e_ignora_o_resto(self):
        subprocess.run(["git", "init", "-q", "--bare", str(self.tmp / "r.git")], check=True)
        subprocess.run(["git", "clone", "-q", str(self.tmp / "r.git"), str(self.tmp / "site")], check=True, capture_output=True)
        site = self.tmp / "site"
        (site / "content").mkdir()
        (site / "content" / "Velha.md").write_text("a", encoding="utf-8")
        self.git("add", ".")
        self.git("commit", "-qm", "1")
        self.git("push", "-q", "-u", "origin", "HEAD")
        self.assertEqual(sem_push(site), [])
        (site / "content" / "Inteligência.md").write_text("a", encoding="utf-8")
        (site / "content" / "index.md").write_text("a", encoding="utf-8")
        (site / "x.py").write_text("a", encoding="utf-8")
        self.git("add", ".")
        self.git("commit", "-qm", "2")
        self.assertEqual(sem_push(site), ["Inteligência"])

    def test_sem_repositorio_nao_quebra(self):
        self.assertEqual(sem_push(self.tmp), [])

    def test_grava_o_quadro_e_nao_apaga_se_a_fila_estiver_quebrada(self):
        for pasta in ("curadoria", "curadoria-dev"):
            (self.tmp / pasta).mkdir()
            (self.tmp / pasta / "fila.json").write_text(json.dumps({"itens": [item("x")]}), encoding="utf-8")
        args = ["--privado", str(self.tmp), "--site", str(self.tmp)]
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(main(args), 0)
        quadro = self.tmp / "scrum" / "Kanban.md"
        antes = quadro.read_text(encoding="utf-8")
        (self.tmp / "curadoria" / "fila.json").write_text("{quebrada", encoding="utf-8")
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(main(args), 1)
        self.assertEqual(quadro.read_text(encoding="utf-8"), antes)


if __name__ == "__main__":
    unittest.main()
