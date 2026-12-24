import tempfile
import unittest
from pathlib import Path

from montar_fila import sortear


class Sortear(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.novo = Path(tmp.name)

    def item(self, origem, **campos):
        arq = self.novo / origem
        arq.parent.mkdir(parents=True, exist_ok=True)
        arq.write_text("---\ntitle: X\ndraft: false\n---\nTexto.\n", encoding="utf-8")
        return {"id": f"site:{origem}", "fase": "revisar-existente", "origem": origem, "status": "pendente", **campos}

    def test_teologia_sem_origem_conhecida_nao_e_sorteada(self):
        self.assertIsNone(sortear([self.item("teologia/A.md")], self.novo, "2026-12-26"))

    def test_teologia_do_autor_entra_no_sorteio(self):
        item = self.item("teologia/A.md", origem_texto="minha")
        self.assertEqual(sortear([item], self.novo, "2026-12-26"), item)

    def test_teologia_copiada_fica_para_a_reescrita_por_pasta(self):
        self.assertIsNone(sortear([self.item("teologia/A.md", origem_texto="copia")], self.novo, "2026-12-26"))

    def test_nota_de_outra_pasta_em_triagem_ou_copiada_nao_e_sorteada(self):
        for campos in ({"origem_texto": "copia"}, {"origem_perguntada": "2026-12-26"}):
            self.assertIsNone(sortear([self.item("notas/A.md", **campos)], self.novo, "2026-12-26"))
        item = self.item("notas/A.md", origem_perguntada="2026-12-26", origem_texto="minha")
        self.assertEqual(sortear([item], self.novo, "2026-12-26"), item)

    def test_notas_continuam_no_sorteio(self):
        item = self.item("notas/A.md")
        self.assertEqual(sortear([item, self.item("teologia/B.md")], self.novo, "2026-12-26"), item)


if __name__ == "__main__":
    unittest.main()
