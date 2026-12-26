"""Testes do editar_desenho.py, com a CLI simulada (não precisam do Obsidian).

Rodar: python -m unittest discover -s .claude/skills/excalidraw-quartz/scripts
"""

import contextlib
import copy
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).parent))
import editar_desenho as ed


def caixa(id_, y, altura=40, grupo=()):
    return {
        "id": id_, "type": "rectangle", "x": 0, "y": y, "width": 100, "height": altura,
        "groupIds": list(grupo), "backgroundColor": "#a5d8ff",
    }  # fmt: skip


def texto(id_, y, conteudo, dono=None, grupo=(), largura=80):
    return {
        "id": id_, "type": "text", "x": 10, "y": y, "width": largura, "height": 20,
        "groupIds": list(grupo), "containerId": dono, "text": conteudo, "originalText": conteudo,
    }  # fmt: skip


CENA = [caixa("c1", 0), texto("t1", 10, "Um", "c1"), caixa("c2", 60), texto("t2", 70, "Dois", "c2")]


class Simulada:
    """Faz o papel da CLI: `depois` é a cena que passa a valer após a edição."""

    def __init__(self, depois=None, aberta=True, persistencia="saved", erro_apply=None):
        self.cena, self.depois = copy.deepcopy(CENA), depois
        self.aberta, self.persistencia, self.erro_apply = aberta, persistencia, erro_apply
        self.pedidos = []

    def __call__(self, cofre, comando, **campos):
        self.pedidos.append((comando, campos))
        if comando == "open":
            self.aberta = True
        elif comando == "read":
            if not self.aberta:
                raise ed.ErroCli("sem aba", "NOT_READY")
            inicio = campos.get("offset", 0)
            pagina = self.cena[inicio : inicio + 3]  # páginas curtas, para testar a leitura completa
            return {"data": {"elements": pagina, "total": len(self.cena), "revision": "r1"}}
        elif comando == "apply":
            if self.erro_apply:
                raise ed.ErroCli("mudou", self.erro_apply)
            self.cena = self.depois if self.depois is not None else self.cena
            return {"persistence": self.persistencia}
        elif comando == "export":
            (cofre / campos["out"]).write_bytes(b"png")
        return {}


class Base(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.pasta = Path(tmp.name)
        cofre = self.pasta / "content"
        (cofre / ".obsidian").mkdir(parents=True)
        (cofre / "notas").mkdir()
        self.desenho = cofre / "notas" / "Mapa.excalidraw.md"
        self.desenho.write_text("original", encoding="utf-8")
        self.copias = self.pasta / "copias"
        self.operacoes = self.pasta / "op.json"
        self.pedir([{"op": "update", "id": "t1", "set": {"text": "Novo"}}])

    def pedir(self, operacoes):
        self.operacoes.write_text(json.dumps(operacoes), encoding="utf-8")

    def rodar(self, cli, *args):
        self.out, self.err = io.StringIO(), io.StringIO()
        with (
            mock.patch.object(ed, "chamar", cli),
            contextlib.redirect_stdout(self.out),
            contextlib.redirect_stderr(self.err),
        ):
            return ed.main([str(a) for a in args])

    def editar(self, cli):
        return self.rodar(cli, "editar", self.desenho, self.operacoes, self.copias)


class Editar(Base):
    def test_guarda_copia_e_usa_a_revisao_lida(self):
        cli = Simulada()
        self.assertEqual(self.editar(cli), 0, self.err)
        self.assertEqual([p.read_text(encoding="utf-8") for p in self.copias.iterdir()], ["original"])
        pedido = next(campos for comando, campos in cli.pedidos if comando == "apply")
        self.assertEqual((pedido["path"], pedido["expectedRevision"]), ("notas/Mapa.excalidraw.md", "r1"))

    def test_abre_so_quando_nao_ha_aba(self):
        aberta, fechada = Simulada(), Simulada(aberta=False)
        self.editar(aberta)
        self.editar(fechada)
        self.assertNotIn("open", [c for c, _ in aberta.pedidos])
        self.assertEqual([c for c, _ in fechada.pedidos].count("open"), 1)

    def test_avisa_quando_a_caixa_cresce_sobre_a_outra(self):
        depois = copy.deepcopy(CENA)
        depois[0]["height"] = 80
        self.assertEqual(self.editar(Simulada(depois)), 2)
        self.assertIn("'Um' e 'Dois' se cobrem", self.err.getvalue())

    def test_nao_avisa_do_que_ja_estava_sobreposto(self):
        cli = Simulada()
        cli.cena[0]["height"] = 80
        self.assertEqual(self.editar(cli), 0)

    def test_avisa_texto_solto_que_sai_da_caixa_do_grupo(self):
        antes = [caixa("c", 0, grupo="g"), texto("t", 5, "curto", grupo="g")]
        depois = [caixa("c", 0, grupo="g"), texto("t", 5, "bem mais longo", grupo="g", largura=300)]
        cli = Simulada(depois)
        cli.cena = antes
        self.assertEqual(self.editar(cli), 2)
        self.assertIn("sai da caixa", self.err.getvalue())

    def test_avisa_elemento_que_sumiu(self):
        self.assertEqual(self.editar(Simulada(CENA[:2])), 2)
        self.assertIn("sumiu sem ser pedido: Dois", self.err.getvalue())

    def test_apagar_caixa_leva_o_texto_sem_aviso(self):
        self.pedir([{"op": "delete", "id": "c2"}])
        self.assertEqual(self.editar(Simulada(CENA[:2])), 0, self.err)

    def test_falha_quando_nao_salvou_ou_a_revisao_mudou(self):
        self.assertEqual(self.editar(Simulada(persistencia="unknown")), 1)
        for copia in self.copias.iterdir():
            copia.unlink()
        self.assertEqual(self.editar(Simulada(erro_apply="STALE_REVISION")), 1)

    def test_operacoes_invalidas_nao_chegam_a_cli(self):
        for conteudo in ("{}", "[]", "texto"):
            self.operacoes.write_text(conteudo, encoding="utf-8")
            cli = Simulada()
            self.assertEqual(self.editar(cli), 1)
            self.assertEqual(cli.pedidos, [])


class LerEImagem(Base):
    def test_ler_mostra_texto_e_caixa(self):
        self.assertEqual(self.rodar(Simulada(), "ler", self.desenho), 0)
        self.assertIn('texto=t2 caixa=c2 100x40 fundo=#a5d8ff | "Dois"', self.out.getvalue())

    def test_imagem_sai_do_vault(self):
        saida = self.pasta / "fora" / "mapa.png"
        self.assertEqual(self.rodar(Simulada(), "imagem", self.desenho, saida), 0)
        self.assertEqual(saida.read_bytes(), b"png")
        self.assertEqual([p.name for p in self.desenho.parent.iterdir()], ["Mapa.excalidraw.md"])

    def test_desenho_fora_de_um_vault(self):
        solto = self.pasta / "Solto.excalidraw.md"
        solto.write_text("x", encoding="utf-8")
        self.assertEqual(self.rodar(Simulada(), "ler", solto), 1)
        self.assertIn("vault", self.err.getvalue())


class Chamar(unittest.TestCase):
    def test_resposta_vazia_ou_com_erro(self):
        def resposta(texto_):
            return mock.patch.object(ed.subprocess, "run", return_value=mock.Mock(stdout=texto_.encode()))

        with resposta(""), self.assertRaisesRegex(ed.ErroCli, "O Obsidian está aberto"):
            ed.chamar(Path("content"), "read")
        with resposta('{"ok": false, "error": {"code": "BUSY", "message": "ocupado"}}'):
            with self.assertRaises(ed.ErroCli) as contexto:
                ed.chamar(Path("content"), "read")
        self.assertEqual(contexto.exception.codigo, "BUSY")


if __name__ == "__main__":
    unittest.main()
