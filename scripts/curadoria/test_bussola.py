import contextlib
import io
import tempfile
import unittest
from pathlib import Path

import bussola

VAULT = Path(__file__).resolve().parents[2] / "content"
NOTA = """---
title: PARA
Friend: "[[Velha]]"
tags:
  - metodo
---

## Conexões

A ideia no centro da [[Bussola]]: **use**.

- ⬆️ **De onde vem:** [[Metodos|Métodos]], que compara este com os outros
- ⬇️ **Leva a:** [[Um]] e [[Sistema J.Decimal.md|JD]], os dois que cuidam das pastas

## Referências

- ⬅️ [[Fora]] não conta aqui
"""


class Bussola(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.pasta = Path(self.tmp.name)
        for nome in ("Metodos", "Um", "Sistema J.Decimal"):
            self.criar(nome, "---\ntitle: x\n---\n")

    def criar(self, nome, texto):
        p = self.pasta / f"{nome}.md"
        p.write_bytes(texto.encode("utf-8"))
        return p

    def rodar(self, nota, *opcoes):
        saida = io.StringIO()
        with contextlib.redirect_stdout(saida):
            codigo = bussola.main([str(nota), "--conteudo", str(self.pasta), *opcoes])
        return codigo, saida.getvalue()

    def test_le_so_a_secao_conexoes(self):
        self.assertEqual(bussola.ligacoes(NOTA), {"Parent": ["Metodos"], "Child": ["Um", "Sistema J.Decimal.md"]})

    def test_grava_troca_as_antigas_e_nao_mexe_no_resto(self):
        nota = self.criar("PARA", NOTA)
        self.assertEqual(self.rodar(nota, "--gravar")[0], 0)
        esperado = NOTA.replace('Friend: "[[Velha]]"\n', "").replace(
            "  - metodo\n---", '  - metodo\nParent: "[[Metodos]]"\nChild:\n  - "[[Um]]"\n  - "[[Sistema J.Decimal.md]]"\n---')
        self.assertEqual(bussola.ler(nota), esperado)
        self.assertIn("ok", self.rodar(nota)[1])

    def test_sem_gravar_nao_muda_a_nota(self):
        nota = self.criar("PARA", NOTA)
        self.assertIn("--gravar", self.rodar(nota)[1])
        self.assertEqual(bussola.ler(nota), NOTA)

    def test_preserva_crlf(self):
        nota = self.criar("PARA", NOTA.replace("\n", "\r\n"))
        self.rodar(nota, "--gravar")
        dados = nota.read_bytes()
        self.assertEqual(dados.count(b"\n"), dados.count(b"\r\n"))

    def test_erros_nao_gravam(self):
        casos = {
            "não encontrada": NOTA.replace("[[Um]]", "[[Sumiu]]"),
            "sem motivo": NOTA.replace(", que compara este com os outros", ""),
        }
        for aviso, texto in casos.items():
            nota = self.criar("PARA", texto)
            codigo, saida = self.rodar(nota, "--gravar")
            self.assertEqual(codigo, 1, aviso)
            self.assertIn(aviso, saida)
            self.assertEqual(bussola.ler(nota), texto)

    def test_publicada_nao_aponta_para_rascunho_mas_rascunho_pode(self):
        self.criar("Um", "---\ndraft: true\n---\n")
        self.assertIn("rascunho", self.rodar(self.criar("PARA", NOTA))[1])
        self.assertEqual(self.rodar(self.criar("PARA", NOTA.replace("title: PARA", "title: PARA\ndraft: true")))[0], 0)

    def test_rascunho_do_lote_pode_citar_outro_do_lote(self):
        lote = self.pasta / bussola.RASCUNHOS
        lote.mkdir(parents=True)
        (lote / "Irmã.md").write_text("---\ndraft: true\n---\n", encoding="utf-8")
        texto = NOTA.replace("[[Um]]", "[[Irmã]]")
        self.assertEqual(self.rodar(self.criar("PARA", texto.replace("title: PARA", "title: PARA\ndraft: true")))[0], 0)
        self.assertEqual(self.rodar(self.criar("PARA", texto))[0], 1)

    def test_publica_nao_cita_privada_mas_privada_cita_publica(self):
        privada = self.pasta / "private" / "claude"
        privada.mkdir(parents=True)
        (privada / "Plano.md").write_text(NOTA.replace("[[Um]]", "[[Agenda]]"), encoding="utf-8", newline="\n")
        (privada / "Agenda.md").write_text("---\ndraft: true\n---\n", encoding="utf-8")
        self.assertEqual(self.rodar(privada / "Plano.md", "--gravar")[0], 0)
        self.assertEqual(self.rodar("--vazamento")[0], 0)
        codigo, saida = self.rodar(self.criar("PARA", NOTA.replace("[[Um]]", "[[Agenda]]")), "--gravar")
        self.assertEqual(codigo, 1)
        self.assertIn("nota privada", saida)

    def test_vazamento_no_texto_nas_propriedades_e_no_rascunho(self):
        lote = self.pasta / bussola.RASCUNHOS
        lote.mkdir(parents=True)
        (self.pasta / "private" / "Agenda.md").write_text("x", encoding="utf-8")
        (self.pasta / "private" / "Um.md").write_text("x", encoding="utf-8")
        (lote / "Nova.md").write_text("ver [[Agenda]]", encoding="utf-8")
        self.criar("Texto", "| [[Agenda\\|a]] | ![[Agenda#x]] | [b](private/Agenda.md) |")
        self.criar("Propriedade", '---\nParent: "[[private/Um]]"\n---\n')
        self.criar("Limpa", "[[Um]] existe dos dois lados e abre a pública; [[Sumiu]] não existe")
        codigo, saida = self.rodar("--vazamento")
        self.assertEqual(codigo, 1)
        self.assertEqual(saida.count("ERRO"), 5, saida)
        self.assertNotIn("Limpa", saida)

    @unittest.skipUnless((VAULT / "private").is_dir(), "sem a pasta privada, como no CI")
    def test_o_vault_de_verdade_nao_vaza(self):
        self.assertEqual(bussola.vazamentos(VAULT, bussola.indice(VAULT)), [])

    def test_modelo_sem_preencher_nao_da_erro(self):
        nota = self.criar("PARA", "---\ntitle: x\n---\n\n## Conexões\n\n%% modelo\n- ⬆️ **De onde vem:** [[ ]], porque\n%%\n")
        self.assertEqual(self.rodar(nota, "--gravar"), (0, "PARA.md: sem bússola\n"))

    def test_nota_sem_setas_fica_como_esta(self):
        texto = "---\nParent: \"[[Metodos]]\"\n---\n\n## Conexões\n\n- [[Um]]\n"
        nota = self.criar("PARA", texto)
        self.assertEqual(self.rodar(nota, "--gravar"), (0, "PARA.md: sem bússola\n"))
        self.assertEqual(bussola.ler(nota), texto)


if __name__ == "__main__":
    unittest.main()
