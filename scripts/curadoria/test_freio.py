import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path

from freio import dias_abertos, lotes_abertos, main


class Freio(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)
        self.a = self.fila("curadoria", ("aguardando-voce", "2026-12-23"), ("aguardando-voce", "2026-12-23"))
        self.b = self.fila("curadoria-dev", ("aguardando-voce", "2026-12-23"), ("pendente", None))

    def fila(self, pasta, *itens):
        arq = self.tmp / pasta / "fila.json"
        arq.parent.mkdir()
        arq.write_text(json.dumps({"itens": [{"status": s, "lote": d} for s, d in itens]}), encoding="utf-8")
        return arq

    def rodar(self, *filas):
        saida = io.StringIO()
        with contextlib.redirect_stdout(saida):
            codigo = main([x for f in filas for x in ("--fila", str(f))])
        return codigo, json.loads(saida.getvalue())

    def test_varios_itens_do_mesmo_lote_contam_um(self):
        self.assertEqual(lotes_abertos([self.a]), [("curadoria", "2026-12-23")])

    def test_mesma_data_em_duas_filas_sao_dois_lotes_e_um_dia(self):
        self.assertEqual(len(lotes_abertos([self.a, self.b])), 2)
        self.assertEqual(dias_abertos([self.a, self.b]), ["2026-12-23"])

    def test_so_conta_aguardando_voce(self):
        c = self.fila("c", ("em-triagem", "2026-12-20"), ("pr-aberto", "2026-12-21"), ("aprovada", "2026-12-22"))
        self.assertEqual(lotes_abertos([c]), [])

    def test_fila_inexistente_e_zero(self):
        self.assertEqual(lotes_abertos([self.tmp / "nao.json"]), [])

    def test_para_com_dois_dias(self):
        self.assertFalse(self.rodar(self.a, self.b)[1]["parar"])
        c = self.fila("c", ("aguardando-voce", "2026-12-22"))
        codigo, saida = self.rodar(self.a, c)
        self.assertEqual((codigo, saida["parar"], saida["dias"]), (0, True, ["2026-12-22", "2026-12-23"]))

    def test_cinco_itens_enchem_so_aquele_curador(self):
        cheia = self.fila("cheia", *[("aguardando-voce", "2026-12-23")] * 5)
        quase = self.fila("quase", *[("aguardando-voce", "2026-12-23")] * 4)
        saida = self.rodar(cheia, quase)[1]
        self.assertEqual(saida["itens"], {"cheia": 5, "quase": 4})
        self.assertEqual((saida["cheios"], saida["parar"]), (["cheia"], False))


if __name__ == "__main__":
    unittest.main()
