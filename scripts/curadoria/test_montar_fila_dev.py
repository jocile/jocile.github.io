"""Testes do inventário do curador-dev.

Rodar: python -X utf8 -m unittest discover -s scripts/curadoria -p "test_*.py" -v
"""

import contextlib
import io
import json
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from montar_fila_dev import avisos, classificar, clones_locais, links_das_notas, main, mesclar, normalizar_repo

VAZIA = {"itens": []}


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


def repo(nome="app", **campos):
    return normalizar_repo(no(name=nome)) | campos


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

    def test_nota_individual_em_subpasta(self):
        (self.pasta / "Java").mkdir()
        self.nota("Java.md", "https://github.com/jocile/app")
        self.nota("Java/App.md", "https://github.com/jocile/app")
        self.assertEqual(links_das_notas(self.pasta, "jocile"), {"app": ["Java.md", "Java/App.md"]})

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


class Fila(unittest.TestCase):
    def test_prioridades(self):
        self.assertEqual(classificar(repo(linguagem="PHP")), ("analisar", 100))
        self.assertEqual(classificar(repo(linguagem="Java")), ("analisar", 200))
        self.assertEqual(classificar(repo(linguagem="Java", pagina="https://x")), ("analisar", 100))
        self.assertEqual(classificar(repo(linguagem="PHP", fork=True)), ("triagem-fork", 300))

    def test_ordem(self):
        fila = mesclar(VAZIA, [repo("f", fork=True), repo("j", linguagem="Java"), repo("velho", push="2024-01-01"),
                               repo("c", linguagem="C++"), repo("novo", push="2026-01-01")], "2026-12-23")
        self.assertEqual([i["nome"] for i in fila["itens"]], ["novo", "velho", "c", "j", "f"])

    def test_item_novo(self):
        item = mesclar(VAZIA, [repo("App")], "2026-12-23")["itens"][0]
        self.assertEqual((item["id"], item["status"], item["lote"]), ("repo:app", "pendente", None))

    def test_preserva_trabalho(self):
        fila = mesclar(VAZIA, [repo("a")], "2026-12-23")
        fila["itens"][0].update(status="aguardando-voce", lote="2026-12-23", avaliacao={"aula": 4})
        novo = mesclar(fila, [repo("a", readme_bytes=900)], "2026-12-24")["itens"][0]
        self.assertEqual((novo["status"], novo["lote"], novo["avaliacao"], novo["readme_bytes"]),
                         ("aguardando-voce", "2026-12-23", {"aula": 4}, 900))

    def test_repositorio_sumiu(self):
        fila = mesclar(VAZIA, [repo("a")], "2026-12-23")
        fila["itens"][0]["status"] = "aprovada"
        item = mesclar(fila, [], "2026-12-24")["itens"][0]
        self.assertEqual((item["status"], item["ausente"]), ("aprovada", True))
        self.assertNotIn("ausente", mesclar({"itens": [item]}, [repo("a")], "2026-12-25")["itens"][0])

    def test_pendente_que_sumiu_sai_da_fila(self):
        fila = mesclar(VAZIA, [repo("a")], "2026-12-23")
        self.assertEqual(mesclar(fila, [], "2026-12-24")["itens"], [])

    def test_privado_nao_entra(self):
        self.assertEqual(mesclar(VAZIA, [repo("a", privado=True)], "2026-12-23")["itens"], [])


class DuasContas(unittest.TestCase):
    def test_mesmo_nome_nas_duas_contas_vira_dois_itens(self):
        fila = mesclar(VAZIA, [repo("App", dono="jocile", conta="principal"),
                               repo("App", dono="turma", conta="exercicios")], "2026-12-23")
        self.assertEqual([i["id"] for i in fila["itens"]], ["repo:app", "repo:turma/app"])

    def test_exercicios_vem_depois_da_conta_principal_e_antes_do_java(self):
        fila = mesclar(VAZIA, [repo("j", linguagem="Java"), repo("e", conta="exercicios", dono="turma"), repo("p"),
                               repo("f", conta="exercicios", dono="turma", fork=True)], "2026-12-23")
        self.assertEqual([(i["nome"], i["prioridade"]) for i in fila["itens"]], [("p", 100), ("e", 150), ("j", 200), ("f", 300)])

    def test_parecidos_do_mais_novo_ao_mais_antigo(self):
        repos = [repo("cadastro6", push="2023-06-16"), repo("cadastro07", push="2023-06-23"),
                 repo("projeto-cadastro", push="2024-01-01"), repo("Cadastro", push="2026-01-01", dono="turma", conta="exercicios"),
                 repo("cadastro-de-clientes"), repo("2048"), repo("cadastro", fork=True)]
        itens = {i["id"]: i for i in mesclar(VAZIA, repos, "2026-12-23")["itens"]}
        self.assertEqual(itens["repo:cadastro6"]["parecidos"], ["repo:turma/cadastro", "repo:projeto-cadastro", "repo:cadastro07"])
        self.assertNotIn("parecidos", itens["repo:cadastro-de-clientes"])
        self.assertNotIn("parecidos", itens["repo:2048"])

    def test_parecido_que_sumiu_sai_do_item(self):
        fila = mesclar(VAZIA, [repo("a1"), repo("a2")], "2026-12-23")
        self.assertNotIn("parecidos", mesclar(fila, [repo("a1")], "2026-12-24")["itens"][0])


class Execucao(ComPasta):
    def setUp(self):
        super().setUp()
        self.saida = self.tmp / "fila.json"
        self.args = ["--usuario", "jocile", "--projetos", str(self.pasta), "--clones", str(self.tmp),
                     "--saida", str(self.saida), "--excluir", "Fora"]

    def rodar(self, returncode, stdout=""):
        real = subprocess.run

        def falso(cmd, **kw):
            if cmd[0] == "gh":
                return subprocess.CompletedProcess(cmd, returncode, stdout, "sem login")
            return real(cmd, **kw)

        with mock.patch("montar_fila_dev.subprocess.run", falso), contextlib.redirect_stdout(io.StringIO()), \
                contextlib.redirect_stderr(io.StringIO()):
            return main(self.args)

    def test_gh_falhou_nao_grava(self):
        self.saida.write_text("original", encoding="utf-8")
        self.assertNotEqual(self.rodar(1), 0)
        self.assertEqual(self.saida.read_text(encoding="utf-8"), "original")

    def test_gh_sem_repositorios_nao_grava(self):
        self.saida.write_text("original", encoding="utf-8")
        self.assertNotEqual(self.rodar(0), 0)
        self.assertEqual(self.saida.read_text(encoding="utf-8"), "original")

    def test_grava_fila_com_notas_e_sem_excluidos(self):
        self.nota("a.md", "https://github.com/jocile/app")
        self.assertEqual(self.rodar(0, "\n".join(json.dumps(no(name=n)) for n in ("App", "fora"))), 0)
        itens = json.loads(self.saida.read_text(encoding="utf-8"))["itens"]
        self.assertEqual([(i["nome"], i["notas"]) for i in itens], [("App", ["a.md"])])

    def test_grava_as_duas_contas(self):
        self.nota("a.md", "---\nquantidade: 2\n---\nhttps://github.com/jocile/app https://github.com/turma/app")
        self.args += ["--exercicios", "turma"]
        self.assertEqual(self.rodar(0, json.dumps(no(name="App"))), 0)
        fila = json.loads(self.saida.read_text(encoding="utf-8"))
        self.assertEqual([(i["id"], i["dono"], i["notas"]) for i in fila["itens"]],
                         [("repo:app", "jocile", ["a.md"]), ("repo:turma/app", "turma", ["a.md"])])
        self.assertEqual(fila["avisos"], [])

    def test_exercicio_sem_nota_nao_gera_aviso(self):
        self.nota("a.md", "https://github.com/jocile/app")
        self.args += ["--exercicios", "turma"]
        self.assertEqual(self.rodar(0, json.dumps(no(name="App"))), 0)
        self.assertEqual(json.loads(self.saida.read_text(encoding="utf-8"))["avisos"], [])

    def test_avisos(self):
        self.nota("a.md", "---\nquantidade: 5\n---\n" + " ".join(
            f"https://github.com/jocile/{r}" for r in ("publico", "secreto", "sumido")))
        self.nota("sem-links.md", "---\nquantidade: 1\n---\n")
        repos = [repo("publico"), repo("secreto", privado=True), repo("solto"), repo("fora")]
        self.assertEqual({(a["tipo"], a["alvo"]) for a in avisos(self.pasta, "jocile", repos, {"fora"})},
                         {("link-privado", "secreto"), ("link-inexistente", "sumido"),
                          ("sem-nota", "solto"), ("quantidade-errada", "a.md")})

    def test_quantidade_soma_tabela_e_notas_da_subpasta(self):
        (self.pasta / "Java").mkdir()
        self.nota("Java.md", "---\nquantidade: 2\n---\nhttps://github.com/jocile/a")
        self.nota("Java/A.md", "https://github.com/jocile/a")
        self.nota("Java/B.md", "https://github.com/jocile/b")
        self.assertEqual(avisos(self.pasta, "jocile", [repo("a"), repo("b")], set()), [])


if __name__ == "__main__":
    unittest.main()
