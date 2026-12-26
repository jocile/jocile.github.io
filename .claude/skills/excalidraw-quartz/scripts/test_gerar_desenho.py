"""Testes do gerar_desenho.py.

Rodar: python -m unittest discover -s .claude/skills/excalidraw-quartz/scripts
"""

import contextlib
import io
import json
import re
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import gerar_desenho as gd

ARVORE = """- Python
  - Básico
    - Variáveis e tipos
    - Um rótulo bem comprido que com certeza não cabe em uma linha só da caixa
  - POO
    - Classes
      - Herança
  - Web
"""


def conceitos(n):
    blocos = "".join(f"  - Bloco {i}\n    - primeira linha\n    - segunda linha do bloco\n" for i in range(n))
    return "- **create_agent** junta as peças\n" + blocos


BUSSOLA = """- A aula expositiva funciona
  - Leste
    - Pode limitar a participação dos alunos
    - Pode ficar monótona
  - Norte
    - Ensinar muito em pouco tempo
  - Sul
  - Oeste
    - Organiza conteúdo complexo
"""


def quadros(n):
    return "- Como funciona\n  - 📚 Preparar (antes)\n    - Uma frase curta sobre a etapa.\n" + "".join(
        f"  - 🔎 Etapa {i}\n    - Uma frase curta sobre a etapa {i}.\n" for i in range(2, n + 1)
    )


def gerar(texto, tipo):
    return gd.montar_desenho(gd.ler_topico(texto), tipo)


def json_do_md(md):
    return json.loads(re.search(r"```json\n(.*?)\n```", md, re.S).group(1))


def formas(elementos):
    return [e for e in elementos if e["type"] in ("rectangle", "ellipse")]


def cruzam(a, b):
    return (
        a["x"] < b["x"] + b["width"]
        and b["x"] < a["x"] + a["width"]
        and a["y"] < b["y"] + b["height"]
        and b["y"] < a["y"] + a["height"]
    )


class LerTopico(unittest.TestCase):
    def test_hierarquia(self):
        raiz = gd.ler_topico(ARVORE)
        self.assertEqual(raiz.titulo, "Python")
        self.assertEqual([f.titulo for f in raiz.filhos], ["Básico", "POO", "Web"])
        self.assertEqual(raiz.filhos[1].filhos[0].filhos[0].titulo, "Herança")

    def test_tab_e_lista_numerada(self):
        raiz = gd.ler_topico("1. A\n\t* B\n\t\t+ C\n\t* D\n")
        self.assertEqual([f.titulo for f in raiz.filhos], ["B", "D"])
        self.assertEqual(raiz.filhos[0].filhos[0].titulo, "C")

    def test_tira_marcacao(self):
        raiz = gd.ler_topico("- `@tool` e [[Langchain|LangChain]]\n  - [site](https://x.y)\n  - [[RAG]]\n")
        self.assertEqual(raiz.titulo, "@tool e LangChain")
        self.assertEqual([f.titulo for f in raiz.filhos], ["site", "RAG"])

    def test_nao_mexe_em_nome_com_sublinhado_ou_asterisco(self):
        raiz = gd.ler_topico("- __init__ e *args\n  - 2 * 3\n")
        self.assertEqual(raiz.titulo, "__init__ e *args")

    def test_negrito_separa_complemento(self):
        raiz = gd.ler_topico("- **create_agent** junta as peças\n  - A\n")
        self.assertEqual((raiz.titulo, raiz.complemento), ("create_agent", "junta as peças"))

    def test_entradas_invalidas(self):
        casos = {
            "vazio": "\n",
            "duas raízes": "- A\n- B\n",
            "texto solto": "- A\n  - B\nparágrafo\n",
            "recuo que não fecha": "- A\n    - B\n  - C\n",
            "item vazio": "- A\n  - \n",
            "quebra o formato %%": "- A\n  - 100%% certo\n",
            "quebra o formato Drawing": "- A\n  - # Drawing\n",
            "sem filhos": "- A\n",
        }
        for nome, texto in casos.items():
            with self.subTest(nome), self.assertRaises(gd.ErroTopico):
                gd.ler_topico(texto)


class QuebraDeLinha(unittest.TestCase):
    def test_cabe_na_largura(self):
        for texto in ("um texto com várias palavras curtas", "palavrasemespaço" * 6):
            linhas = gd.quebrar(texto, 200, 20)
            self.assertTrue(all(gd.largura_texto(l, 20) <= 200 for l in linhas))
            self.assertEqual("".join(linhas).replace(" ", ""), texto.replace(" ", ""))


class RegrasDeQualquerDesenho(unittest.TestCase):
    casos = [(ARVORE, "arvore")] + [(conceitos(n), "conceitos") for n in (4, 5, 6)] + [(BUSSOLA, "bussola")]
    casos += [(quadros(n), "quadros") for n in (3, 6, 8)]

    def cada(self):
        return [gerar(texto, tipo) for texto, tipo in self.casos]

    def test_ids_unicos_de_8_caracteres(self):
        for els in self.cada():
            ids = [e["id"] for e in els]
            self.assertEqual(len(ids), len(set(ids)))
            self.assertTrue(all(re.fullmatch(r"[0-9a-zA-Z]{8}", i) for i in ids))

    def test_formas_nao_se_cruzam(self):
        for els in self.cada():
            f = formas(els)
            for i, a in enumerate(f):
                for b in f[i + 1 :]:
                    self.assertFalse(cruzam(a, b), (a["id"], b["id"]))

    def test_largura_constante(self):
        for els, (_, tipo) in zip(self.cada(), self.casos):
            esquerda = min(e["x"] for e in formas(els))
            direita = max(e["x"] + e["width"] for e in formas(els))
            self.assertEqual((esquerda, direita), (0, gd.LARGURA_BUSSOLA if tipo == "bussola" else gd.LARGURA))

    def test_texto_cabe_na_forma(self):
        for els in self.cada():
            por_id = {e["id"]: e for e in els}
            for t in (e for e in els if e["type"] == "text"):
                if t["containerId"]:
                    dono = por_id[t["containerId"]]
                    self.assertIn({"id": t["id"], "type": "text"}, dono["boundElements"])
                else:
                    dono = next(f for f in formas(els) if f["groupIds"] == t["groupIds"])
                self.assertGreaterEqual(t["x"], dono["x"])
                self.assertGreaterEqual(t["y"], dono["y"])
                self.assertLessEqual(t["x"] + t["width"], dono["x"] + dono["width"])
                self.assertLessEqual(t["y"] + t["height"], dono["y"] + dono["height"])
                for linha in t["text"].split("\n"):
                    self.assertLessEqual(gd.largura_texto(linha, t["fontSize"]), t["width"] + 0.01)

    def test_setas_retas_e_presas(self):
        for els in self.cada():
            por_id = {e["id"]: e for e in els}
            for seta in (e for e in els if e["type"] == "arrow"):
                self.assertEqual(len(seta["points"]), 2)  # mais de 2 vira curva no site
                pontas = [b for b in (seta["startBinding"], seta["endBinding"]) if b]
                self.assertTrue(pontas)
                for b in pontas:
                    self.assertIn({"id": seta["id"], "type": "arrow"}, por_id[b["elementId"]]["boundElements"])

    def test_mesma_entrada_mesma_saida(self):
        self.assertEqual(self.cada(), self.cada())


class Tipos(unittest.TestCase):
    def test_arvore_tem_uma_caixa_por_item_e_uma_ponta_por_filho(self):
        els = gerar(ARVORE, "arvore")
        self.assertEqual(len(formas(els)), 8)
        self.assertEqual(sum(e.get("endArrowhead") == "arrow" for e in els), 7)

    def test_rotulos_repetidos_na_arvore(self):
        els = gerar("- A\n  - B\n    - X\n  - C\n    - X\n", "arvore")
        self.assertEqual(len({e["id"] for e in els}), len(els))

    def test_conceitos_liga_o_centro_a_cada_bloco(self):
        for n in (4, 5, 6):
            els = gerar(conceitos(n), "conceitos")
            centro = next(e for e in els if e["type"] == "ellipse")
            setas = [e for e in els if e["type"] == "arrow"]
            self.assertEqual(len(setas), n)
            self.assertEqual({s["startBinding"]["elementId"] for s in setas}, {centro["id"]})
            self.assertEqual(len({s["endBinding"]["elementId"] for s in setas}), n)

    def test_conceitos_recusa_quantidade_ou_nivel_errado(self):
        fundo = conceitos(4) + "      - quarto nível\n"
        for texto in (conceitos(3), conceitos(7), fundo):
            with self.assertRaises(gd.ErroTopico):
                gerar(texto, "conceitos")

    def test_bussola_poe_cada_lado_na_sua_posicao(self):
        els = gerar(BUSSOLA, "bussola")
        titulos = {e["text"].replace("\n", " "): e for e in els if e["type"] == "text"}
        dono = {f["groupIds"][0]: f for f in formas(els) if f["groupIds"]}
        n, s, o, l = (
            dono[titulos[t]["groupIds"][0]] for t in ("De onde vem?", "Aonde leva?", "O que apoia?", "O que contesta ou falta?")
        )
        centro = next(f for f in formas(els) if not f["groupIds"])
        self.assertLess(n["y"] + n["height"], centro["y"])
        self.assertGreater(s["y"], centro["y"] + centro["height"])
        self.assertLess(o["x"] + o["width"], centro["x"])
        self.assertGreater(l["x"], centro["x"] + centro["width"])
        self.assertEqual(s["height"], gd.VAZIO_BUSSOLA)  # lado sem itens fica em branco para preencher
        setas = [(e["startBinding"]["elementId"], e["endBinding"]["elementId"]) for e in els if e["type"] == "arrow"]
        c = centro["id"]
        self.assertCountEqual(setas, [(n["id"], c), (o["id"], c), (l["id"], c), (c, s["id"])])

    def test_bussola_recusa_lado_faltando_repetido_ou_nivel_a_mais(self):
        for texto in (
            BUSSOLA.replace("  - Sul\n", ""),
            BUSSOLA.replace("Sul", "Norte"),
            BUSSOLA.replace("Sul", "Centro"),
            BUSSOLA + "      - quarto nível\n",
        ):
            with self.assertRaises(gd.ErroTopico):
                gerar(texto, "bussola")

    def test_quadros_seguem_a_ordem_de_leitura(self):
        els = gerar(quadros(5), "quadros")
        f = [e for e in formas(els) if e["groupIds"]]
        self.assertEqual([(e["x"] > 0) for e in f], [False, True, False, True, False])
        self.assertEqual([e["y"] for e in f], sorted(e["y"] for e in f))
        setas = [(e["startBinding"]["elementId"], e["endBinding"]["elementId"]) for e in els if e["type"] == "arrow"]
        self.assertEqual(setas, [(a["id"], b["id"]) for a, b in zip(f, f[1:])])
        textos = [e["text"].replace("\n", " ") for e in els if e["type"] == "text"]
        self.assertIn("1. Preparar (antes)", textos)
        self.assertIn("5. Etapa 5", textos)
        self.assertEqual(textos.count("🔎"), 4)
        self.assertEqual([e["strokeStyle"] for e in f], ["dashed"] + ["solid"] * 4)

    def test_quadros_setas_nao_atravessam_quadro(self):
        els = gerar(quadros(8), "quadros")
        for s in (e for e in els if e["type"] == "arrow"):
            (x, y), (dx, dy) = (s["x"], s["y"]), s["points"][1]
            for q in formas(els):
                for p in range(11):
                    px, py = x + dx * p / 10, y + dy * p / 10
                    dentro = q["x"] < px < q["x"] + q["width"] and q["y"] < py < q["y"] + q["height"]
                    self.assertFalse(dentro)

    def test_quadros_sem_emoji_e_quantidade_errada(self):
        els = gerar("- A\n  - B\n  - C\n  - 2 de abril\n", "quadros")
        self.assertIn("3. 2 de abril", [e["text"] for e in els if e["type"] == "text"])
        for texto in (quadros(2), quadros(9), quadros(3) + "      - quarto nível\n"):
            with self.assertRaises(gd.ErroTopico):
                gerar(texto, "quadros")

    def test_arvore_recusa_niveis_demais(self):
        texto = "".join("  " * i + f"- n{i}\n" for i in range(gd.NIVEIS_ARVORE + 1))
        with self.assertRaises(gd.ErroTopico):
            gerar(texto, "arvore")


class Arquivo(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.pasta = Path(tmp.name)
        self.topico = self.pasta / "topico.md"
        self.topico.write_text(ARVORE, encoding="utf-8")
        self.saida = self.pasta / "Mapa de Python.excalidraw.md"

    def rodar(self, *extra, saida=None):
        self.stdout, self.stderr = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(self.stdout), contextlib.redirect_stderr(self.stderr):
            return gd.main(["arvore", str(self.topico), str(saida or self.saida), *extra])

    def test_gera_formato_do_obsidian(self):
        self.assertEqual(self.rodar(), 0)
        bruto = self.saida.read_bytes()
        self.assertNotIn(b"\r\n", bruto)
        md = bruto.decode("utf-8")
        self.assertTrue(md.startswith("---\n\nexcalidraw-plugin: parsed\n"))
        self.assertIn("![[Mapa de Python.excalidraw|static]]", self.stdout.getvalue())
        textos = {e["id"]: e["rawText"] for e in json_do_md(md)["elements"] if e["type"] == "text"}
        secao = md.split("## Text Elements\n")[1].split("%%\n## Drawing")[0]
        self.assertEqual({i: t for t, i in re.findall(r"(.+?) \^(\w{8})\n\n", secao, re.S)}, textos)

    def test_nao_sobrescreve_sem_opcao(self):
        self.saida.write_text("ajustado à mão", encoding="utf-8")
        self.assertEqual(self.rodar(), 1)
        self.assertEqual(self.saida.read_text(encoding="utf-8"), "ajustado à mão")
        self.assertIn("já existe", self.stderr.getvalue())
        self.assertEqual(self.rodar("--sobrescrever"), 0)
        self.assertIn("excalidraw-plugin", self.saida.read_text(encoding="utf-8"))

    def test_topico_invalido_nao_apaga_o_desenho(self):
        self.saida.write_text("ajustado à mão", encoding="utf-8")
        self.topico.write_text("- A\n- B\n", encoding="utf-8")
        self.assertEqual(self.rodar("--sobrescrever"), 1)
        self.assertEqual(self.saida.read_text(encoding="utf-8"), "ajustado à mão")

    def test_recusa_nome_ou_pasta_errados(self):
        for nome in ("Mapa.md", "Mapa #1.excalidraw.md", "nao-existe/Mapa.excalidraw.md"):
            with self.subTest(nome):
                self.assertEqual(self.rodar(saida=self.pasta / nome), 1)


if __name__ == "__main__":
    unittest.main()
