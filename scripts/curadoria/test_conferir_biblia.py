import contextlib
import io
import tempfile
import unittest
from pathlib import Path

from conferir_biblia import LIVROS, achar_livro, citacoes, endereco, main, nao_lidas

CAPITULOS = {"Números/Num 23": 30, "Neemias/Nee 9": 38, "Neemias/Nee 13": 31, "João/Jo 1": 51, "João/Jo 3": 36, "João/Jo 5": 47, "1 João/1 Jo 4": 21,
             "Jó/Jó 23": 17, "Salmos/Sal 22": 31, "Salmos/Sal 139": 24, "Gênesis/Gen 1": 31, "Gênesis/Gen 2": 25, "Judas/Jud 1": 25,
             "Oseias/Ose 1": 11, "Tito/Tito 2": 15, "Romanos/Rom 11": 36}


class Conferir(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.biblia = Path(tmp.name)
        for nome, total in CAPITULOS.items():
            arq = self.biblia / f"{nome}.md"
            arq.parent.mkdir(exist_ok=True)
            arq.write_text("##### X\n\n***\n\n" + "\n\n".join(f"###### {v}\n\nTexto {v}." for v in range(1, total + 1)) + "\n\n***\n\n[[X]]\n",
                           encoding="utf-8")

    def refs(self, texto):
        return [(c["ref"], c["situacao"]) for c in citacoes(texto, self.biblia)]

    def test_endereco_para_comparar_traducoes(self):
        self.assertEqual(len(LIVROS), 66)
        for ref, fim in {"Gênesis 1:1": "1/1/1", "1 Samuel 15": "9/15", "Marcos 6": "41/6", "Jeremias 18:7-10": "24/18/7", "Filemon 1:3, 5": "57/1/3",
                         "Apocalipse 22": "66/22"}.items():
            self.assertEqual(endereco(ref), f"https://bolls.life/NAA/{fim}/", ref)

    def test_opcao_link_so_para_o_que_existe(self):
        with contextlib.redirect_stdout(io.StringIO()) as saida:
            retorno = main(["--ref", "Nm 23:19; Jo 3:99", "--link", "--biblia", str(self.biblia)])
        self.assertEqual(retorno, 1)
        self.assertIn("[Números 23:19](https://bolls.life/NAA/4/23/19/)", saida.getvalue())
        self.assertNotIn("bolls.life/NAA/43", saida.getvalue())

    def test_referencia_dentro_de_link_continua_conferida(self):
        self.assertEqual(self.refs("([Números 23:19](https://bolls.life/NAA/4/23/19/))"), [("Números 23:19", "ok")])

    def test_nomes_abreviacoes_e_numeros(self):
        for escrito, livro in {"Nm": "Números", "Sal": "Salmos", "Salmo": "Salmos", "I Sam": "1 Samuel", "1ª Coríntios": "1 Coríntios", "III João": "3 João",
                               "1Jo": "1 João", "Tia": "Tiago", "Êx": "Êxodo", "Apoc": "Apocalipse"}.items():
            self.assertEqual(achar_livro(escrito), (livro, True), escrito)

    def test_jo_com_acento_nao_e_joao(self):
        self.assertEqual(self.refs("Jó 23:13 e Jo 3:16"), [("Jó 23:13", "ok"), ("João 3:16", "ok")])

    def test_livro_com_grafia_errada_e_capitulo_que_nao_existe(self):
        self.assertEqual(self.refs("(Nemias 23:19)"), [("Neemias 23:19", "nao-existe")])
        self.assertEqual(self.refs("(Nemias 9:5)"), [("Neemias 9:5", "grafia")])

    def test_versiculo_que_nao_existe(self):
        self.assertEqual(self.refs("João 3:37"), [("João 3:37", "nao-existe")])

    def test_ponto_lista_e_intervalo(self):
        self.assertEqual(self.refs("Tito 2.13; Sal. 139.7,8; Rm 11:33-36"), [("Tito 2:13", "ok"), ("Salmos 139:7,8", "ok"), ("Romanos 11:33-36", "ok")])
        self.assertEqual(self.refs("Rm 11:33-40"), [("Romanos 11:33-40", "nao-existe")])

    def test_mesmo_livro_depois_do_ponto_e_virgula(self):
        self.assertEqual(self.refs("João 3:33; 5:44"), [("João 3:33", "ok"), ("João 5:44", "ok")])

    def test_numero_do_livro_seguinte_nao_vira_versiculo(self):
        self.assertEqual(self.refs("João 3:16, 1 João 4:10"), [("João 3:16", "ok"), ("1 João 4:10", "ok")])
        self.assertEqual(self.refs("João 3:16; 1 João 4:10"), [("João 3:16", "ok"), ("1 João 4:10", "ok")])

    def test_intervalo_entre_capitulos(self):
        self.assertEqual(self.refs("Gn 1:1-2:3"), [("Gênesis 1:1-2:3", "ok")])
        self.assertEqual(self.refs("Gn 1:1-2:40")[0][1], "nao-existe")

    def test_so_o_capitulo_e_livro_de_um_capitulo(self):
        self.assertEqual(self.refs("O Salmo 22 e Judas 3"), [("Salmos 22", "capitulo"), ("Judas 1:3", "ok")])
        self.assertEqual(self.refs("Neemias 14"), [("Neemias 14", "nao-existe")])

    def test_o_que_nao_e_referencia(self):
        for texto in ("Os 144.000 selados", "Python 3:12", "vídeo (1:06)", "https://x.com/Jo-3:16", "```python\nJo 3:99\n```", "![[Salmo 200.png]]"):
            self.assertEqual(self.refs(texto), [], texto)

    def test_livro_sem_numero_nao_e_adivinhado(self):
        self.assertEqual(self.refs("(Pedro 2:19)"), [("? Pedro 2:19", "sem-numero")])

    def test_palavra_antes_do_numero_do_livro(self):
        self.assertEqual(self.refs("Em 1 João 4:8 e Jo 3:16"), [("1 João 4:8", "ok"), ("João 3:16", "ok")])

    def test_avisa_o_que_nao_soube_ler(self):
        self.assertEqual(nao_lidas("| Batismo | 3:13-17 | 1:9 |\nJo 3:16; 5:24\nJesus ora (1.35)\n## 2.2. Título"), [1, 3])
        self.assertEqual(nao_lidas("|Vida|Jer:10; João 5:26|\nI Tess:9\nAtenção: 3 itens\nJoão: 3 anos"), [1, 2])

    def test_diagrama_mermaid_entra_na_conferencia(self):
        self.assertEqual(self.refs("```mermaid\nA[Jo 3:16]\n```\nJo 5:1"), [("João 3:16", "ok"), ("João 5:1", "ok")])

    def test_negrito_e_linha(self):
        achadas = citacoes("a\n\n**João 3:16**", self.biblia)
        self.assertEqual((achadas[0]["linha"], achadas[0]["texto"]), (3, "(16) Texto 16."))

    def rodar(self, *args):
        saida = io.StringIO()
        with contextlib.redirect_stdout(saida), contextlib.redirect_stderr(saida):
            return main([*args]), saida.getvalue()

    def test_comando(self):
        nota = self.biblia / "Nota.md"
        nota.write_text("João 3:16 e Nemias 23:19", encoding="utf-8")
        codigo, saida = self.rodar(str(nota), "--so-problemas", "--biblia", str(self.biblia))
        self.assertEqual(codigo, 1)
        self.assertIn("2 referências, 1 com problema", saida)
        self.assertNotIn("João 3:16", saida)
        self.assertIn("(17) Texto 17.", self.rodar("--ref", "Jó 23", "--biblia", str(self.biblia))[1])

    def test_sem_a_biblia_manda_parar(self):
        codigo, saida = self.rodar("--ref", "Jo 3:16", "--biblia", str(self.biblia / "nao"))
        self.assertEqual(codigo, 2)
        self.assertIn("Não cite de memória", saida)


if __name__ == "__main__":
    unittest.main()
