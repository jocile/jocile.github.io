import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path

from triagem_origem import main, sinais, trechos_iguais

CURTA = "---\ntitle: Curta\ndraft: false\n---\nUma nota pequena, com palavras do autor.\n"
LONGO = "palavra " * 120


def nota(titulo, corpo, draft="false"):
    return f"---\ntitle: \"{titulo}\"\ndraft: {draft}\n---\n{corpo}\n"


class Sinais(unittest.TestCase):
    def test_ortografia_antiga_e_sinal_de_copia(self):
        s = sinais(nota("X", "A idéia e a conseqüência da assembléia."))
        self.assertTrue(s["suspeita"])
        self.assertEqual(s["antigas"], ["assembléia", "conseqüência", "idéia"])

    def test_ortografia_atual_nao_e_sinal(self):
        s = sinais(nota("X", "A ideia, a consequência, a plateia, a Judeia e a Galileia."))
        self.assertEqual((s["suspeita"], s["antigas"]), (False, []))

    def test_paragrafos_longos_sao_sinal(self):
        self.assertTrue(sinais(nota("X", LONGO))["suspeita"])
        self.assertFalse(sinais(nota("X", "\n\n".join(["palavra " * 20] * 6)))["suspeita"])

    def test_tabela_e_codigo_longos_nao_sao_paragrafo(self):
        tabela = "| a | b |\n| --- | --- |\n" + "| palavra palavra | palavra palavra |\n" * 60
        self.assertFalse(sinais(nota("X", tabela + "\n```mermaid\n" + LONGO + "\n```"))["suspeita"])

    def test_lista_sem_linha_em_branco_nao_e_paragrafo_longo(self):
        for marca in ("- ", "* ", "1. ", "  - "):
            s = sinais(nota("X", "\n".join([marca + "palavra " * 12] * 20)))
            self.assertEqual((s["suspeita"], s["parte_longa"]), (False, 0.0), marca)

    def test_reconhece_fonte_citada(self):
        self.assertFalse(sinais(CURTA)["fonte"])
        self.assertTrue(sinais(nota("X", "Texto.\n\n## Referências\n- Livro"))["fonte"])
        self.assertTrue(sinais(nota("X", "Veja https://exemplo.com"))["fonte"])

    def test_restos_de_ia(self):
        s = sinais(nota("X", "As fontes fornecidas mostram isso. É importante destacar o resto."))
        self.assertEqual(len(s["ia"]), 2)


class ComandoSinais(unittest.TestCase):
    def test_mostra_os_sinais_de_uma_nota(self):
        with tempfile.TemporaryDirectory() as tmp:
            arq = Path(tmp) / "x.md"
            arq.write_text(nota("X", LONGO), encoding="utf-8")
            saida = io.StringIO()
            with contextlib.redirect_stdout(saida):
                codigo = main(["sinais", str(arq)])
            self.assertEqual((codigo, json.loads(saida.getvalue())["suspeita"]), (0, True))


class Comparar(unittest.TestCase):
    def test_acha_seis_palavras_seguidas_sem_ligar_para_pontuacao(self):
        antigo = nota("X", "No princípio, o homem entrou na casa de Pedro e sentou.")
        novo = nota("Y", "Depois disso o homem entrou na casa de João.")
        self.assertEqual(trechos_iguais(antigo, novo), ["o homem entrou na casa de"])

    def test_junta_janelas_vizinhas_num_trecho_so(self):
        frase = "um dois três quatro cinco seis sete oito"
        self.assertEqual(trechos_iguais(frase, "antes " + frase + " depois"), [frase])

    def test_texto_proprio_nao_tem_trecho(self):
        self.assertEqual(trechos_iguais("um dois três quatro cinco seis", "um dois três quatro cinco sete"), [])


class Fluxo(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.raiz = Path(tmp.name)
        self.novo, self.diario = self.raiz / "content", self.raiz / "diario"
        self.fila = self.raiz / "fila.json"
        self.diario.mkdir()
        self.gravar_notas({
            "teologia/Deus/Limpa.md": CURTA,
            "teologia/Deus/Copia com fonte.md": nota("Cópia com fonte", LONGO * 3 + "\n\n## Referências\n- Livro"),
            "teologia/Deus/Copia sem fonte.md": nota("Cópia sem fonte", LONGO),
            "teologia/Deus/Sub/Filha.md": nota("Filha", "Texto."),
            "teologia/Jesus/Oculta.md": nota("Oculta", LONGO * 50, "true"),
            "teologia/Solta.md": nota("Solta", "Texto."),
            "notas/Python.md": nota("Python", LONGO * 9),
        })

    def gravar_notas(self, notas):
        for caminho, texto in notas.items():
            arq = self.novo / caminho
            arq.parent.mkdir(parents=True, exist_ok=True)
            arq.write_text(texto, encoding="utf-8")
        self.gravar_fila([{"id": f"site:{c}", "fase": "revisar-existente", "origem": c, "status": "pendente", "lote": None}
                          for c in notas])

    def gravar_fila(self, itens):
        self.fila.write_text(json.dumps({"atualizado": "2026-12-23", "itens": itens}, ensure_ascii=False), encoding="utf-8")

    def itens(self):
        return json.loads(self.fila.read_text(encoding="utf-8"))["itens"]

    def item(self, caminho):
        return next(i for i in self.itens() if i["origem"] == caminho)

    def rodar(self, comando, *extra):
        saida = io.StringIO()
        with contextlib.redirect_stdout(saida):
            codigo = main([comando, "--fila", str(self.fila), "--novo", str(self.novo), *extra])
        return codigo, saida.getvalue()

    def perguntar(self, *extra, dia="2026-12-26"):
        return self.rodar("perguntar", "--dia", dia, *extra)[1]

    def responder(self, texto, dia="2026-12-26"):
        (self.diario / f"{dia}.md").write_text(texto, encoding="utf-8")
        return json.loads(self.rodar("aplicar", "--diario", str(self.diario))[1])

    @staticmethod
    def marcar(texto, *titulos, conferido=True):
        """Marca como do autor as notas com esses títulos e, se pedido, confirma a pasta."""
        linhas = []
        for linha in texto.split("\n"):
            if any(f"|{t}]]" in linha for t in titulos) or (conferido and "pasta conferida" in linha):
                linha = linha.replace("- [ ]", "- [x]", 1)
            linhas.append(linha)
        return "\n".join(linhas)

    # perguntar

    def test_pergunta_uma_pasta_inteira_com_as_de_sinal_primeiro(self):
        texto = self.perguntar()
        self.assertIn("Deus", texto.split("\n")[0])
        posicoes = [texto.index(f"|{t}]]") for t in ("Cópia sem fonte", "Cópia com fonte", "Curta")]
        self.assertEqual(posicoes, sorted(posicoes))
        for fora in ("Filha", "Oculta", "Solta", "Python"):
            self.assertNotIn(fora, texto)
        self.assertEqual(texto.count("- [ ]"), 4)

    def test_nota_oculta_nao_puxa_a_pasta_para_a_frente(self):
        self.assertNotIn("Jesus", self.perguntar("--dry-run").split("\n")[0])

    def test_o_autor_pode_escolher_a_pasta(self):
        self.assertIn("|Oculta]]", self.perguntar("--dry-run", "--pasta", "Jesus"))
        self.assertIn("|Filha]]", self.perguntar("--dry-run", "--pasta", "Deus/Sub"))
        self.assertIn("|Solta]]", self.perguntar("--dry-run", "--pasta", "teologia"))
        self.assertIn("|Python]]", self.perguntar("--dry-run", "--pasta", "notas"))
        self.assertIn("Nenhuma nota", self.perguntar("--dry-run", "--pasta", "Não existe"))

    def test_fora_de_teologia_so_pergunta_a_pasta_que_o_autor_pedir(self):
        self.gravar_fila([i for i in self.itens() if i["origem"].startswith("notas/")])
        self.assertIn("Nenhuma nota", self.perguntar())
        r = self.responder(self.marcar(self.perguntar("--pasta", "notas")))
        self.assertEqual(r["copias"], ["notas/Python.md"])
        self.assertEqual(json.loads(self.rodar("proximas")[1])["pasta"], "notas")

    def test_restos_de_ia_vem_depois_das_copias_e_antes_das_limpas(self):
        self.gravar_notas({"teologia/A.md": nota("A limpa", "Texto do autor.\n\n" * 30), "teologia/B.md": nota("B cópia", LONGO),
                           "teologia/C.md": nota("C de IA", "As fontes fornecidas dizem.\n\nÉ importante destacar.")})
        texto = self.perguntar()
        posicoes = [texto.index(f"|{t}]]") for t in ("B cópia", "C de IA", "A limpa")]
        self.assertEqual(posicoes, sorted(posicoes))

    def test_registra_a_data_sem_mudar_o_status(self):
        self.perguntar()
        i = self.item("teologia/Deus/Limpa.md")
        self.assertEqual((i["origem_perguntada"], i["status"]), ("2026-12-26", "pendente"))
        self.assertNotIn("origem_perguntada", self.item("teologia/Solta.md"))

    def test_dry_run_nao_grava(self):
        antes = self.fila.read_text(encoding="utf-8")
        self.assertIn("pasta conferida", self.perguntar("--dry-run"))
        self.assertEqual(self.fila.read_text(encoding="utf-8"), antes)

    def test_nao_pergunta_outra_pasta_com_uma_em_aberto(self):
        self.perguntar()
        texto = self.perguntar(dia="2026-12-27")
        self.assertNotIn("- [ ]", texto)
        self.assertIn("2026-12-26", texto)

    def test_so_pergunta_a_proxima_pasta_quando_falta_pouco_para_reescrever(self):
        self.gravar_notas({**{f"teologia/Deus/N{n}.md": nota(f"N{n}", LONGO) for n in range(5)}, "teologia/Solta.md": nota("Solta", "Texto.")})
        self.responder(self.marcar(self.perguntar()))
        self.assertNotIn("- [ ]", self.perguntar(dia="2026-12-27"))
        self.gravar_fila([i | {"status": "aprovada"} if i["origem"].endswith("N0.md") else i for i in self.itens()])
        self.assertIn("|Solta]]", self.perguntar(dia="2026-12-27"))

    def test_diz_quando_acabou(self):
        self.gravar_fila([self.item("teologia/Solta.md") | {"origem_texto": "minha"}, self.item("teologia/Deus/Limpa.md") | {"status": "aprovada"},
                          self.item("teologia/Deus/Limpa.md") | {"origem": "teologia/Sumiu.md"}])
        self.assertIn("Nenhuma nota", self.perguntar())

    # aplicar

    def test_o_que_nao_foi_marcado_e_copia(self):
        r = self.responder(self.marcar(self.perguntar(), "Curta"))
        self.assertEqual(r["copias"], ["teologia/Deus/Copia sem fonte.md", "teologia/Deus/Copia com fonte.md"])
        self.assertEqual(r["minhas"], ["teologia/Deus/Limpa.md"])
        self.assertEqual(self.item("teologia/Deus/Copia sem fonte.md")["origem_texto"], "copia")
        self.assertEqual(self.item("teologia/Deus/Limpa.md")["origem_texto"], "minha")

    def test_sem_confirmar_a_pasta_nada_muda(self):
        r = self.responder(self.marcar(self.perguntar(), "Curta", conferido=False))
        self.assertEqual((r["copias"], r["minhas"], len(r["abertas"])), ([], [], 3))
        self.assertNotIn("origem_texto", self.item("teologia/Deus/Limpa.md"))

    def test_nunca_mexe_nas_notas_do_site(self):
        antes = {p: p.read_bytes() for p in self.novo.rglob("*.md")}
        self.responder(self.marcar(self.perguntar(), "Curta"))
        self.assertEqual({p: p.read_bytes() for p in self.novo.rglob("*.md")}, antes)

    def test_guarda_a_fonte_que_o_autor_escreveu(self):
        texto = "\n".join(linha + " fonte: Champlin, v. 1" if "|Cópia sem fonte]]" in linha else linha for linha in self.perguntar().split("\n"))
        self.responder(self.marcar(texto))
        self.assertEqual(self.item("teologia/Deus/Copia sem fonte.md")["fonte_informada"], "Champlin, v. 1")
        self.assertNotIn("fonte_informada", self.item("teologia/Deus/Copia com fonte.md"))

    def test_nota_apagada_da_lista_volta_a_ser_perguntada_depois(self):
        texto = "\n".join(linha for linha in self.perguntar().split("\n") if "|Curta]]" not in linha)
        r = self.responder(self.marcar(texto))
        self.assertNotIn("teologia/Deus/Limpa.md", r["copias"] + r["abertas"])
        i = self.item("teologia/Deus/Limpa.md")
        self.assertFalse("origem_texto" in i or "origem_perguntada" in i)

    def test_so_le_a_secao_da_triagem(self):
        self.perguntar()
        r = self.responder("## 1. Outra\n- [x] [[teologia/Deus/Limpa|Curta]]\n- [x] pasta conferida\n\n## Triagem de origem: teologia/Deus\n\n## Fim\n- [x] pasta conferida\n")
        self.assertEqual((r["copias"], r["minhas"]), ([], []))

    def test_nao_aplica_duas_vezes(self):
        texto = self.marcar(self.perguntar())
        self.responder(texto)
        self.assertEqual(self.responder(texto), {"copias": [], "minhas": [], "abertas": []})

    def test_relatorio_que_sumiu_deixa_tudo_em_aberto(self):
        self.perguntar()
        codigo, saida = self.rodar("aplicar", "--diario", str(self.diario))
        self.assertEqual((codigo, len(json.loads(saida)["abertas"])), (0, 3))

    # proximas

    def test_proximas_traz_a_pasta_confirmada_da_maior_para_a_menor(self):
        self.responder(self.marcar(self.perguntar(), "Curta"))
        codigo, saida = self.rodar("proximas")
        r = json.loads(saida)
        self.assertEqual((codigo, r["pasta"]), (0, "teologia/Deus"))
        self.assertEqual([n["origem"] for n in r["notas"]], ["teologia/Deus/Copia com fonte.md", "teologia/Deus/Copia sem fonte.md"])

    def test_proximas_termina_uma_pasta_antes_da_outra(self):
        self.responder(self.marcar(self.perguntar()))
        self.responder(self.marcar(self.perguntar("--pasta", "Jesus", dia="2026-12-27")), dia="2026-12-27")
        self.assertEqual(json.loads(self.rodar("proximas")[1])["pasta"], "teologia/Deus")
        self.gravar_fila([i | {"status": "aprovada"} if "/Deus/" in i["origem"] else i for i in self.itens()])
        self.assertEqual(json.loads(self.rodar("proximas")[1])["pasta"], "teologia/Jesus")

    def test_sem_copia_confirmada_sai_com_1(self):
        self.responder(self.marcar(self.perguntar(), "Curta", "Cópia sem fonte", "Cópia com fonte"))
        self.assertEqual(self.rodar("proximas")[0], 1)

    # área: teologia é do Esdras; o resto, do curador-notas

    def test_cada_area_recebe_so_as_suas_copias(self):
        self.responder(self.marcar(self.perguntar()))
        self.responder(self.marcar(self.perguntar("--area", "notas", "--pasta", "notas", dia="2026-12-27")), dia="2026-12-27")
        self.assertEqual(json.loads(self.rodar("proximas", "--area", "teologia")[1])["pasta"], "teologia/Deus")
        self.assertEqual(json.loads(self.rodar("proximas", "--area", "notas")[1])["pasta"], "notas")

    def test_pasta_aberta_de_uma_area_nao_trava_a_outra(self):
        self.perguntar("--area", "teologia", dia="2026-12-26-teologia")
        self.assertIn("Python", self.perguntar("--area", "notas", "--pasta", "notas"))

    def test_curador_nao_pergunta_teologia_nem_se_pedirem(self):
        self.assertIn("Nenhuma nota", self.perguntar("--area", "notas"))
        self.assertIn("Nenhuma nota", self.perguntar("--area", "notas", "--pasta", "teologia/Deus"))

    def test_relatorio_do_esdras_tem_nome_proprio(self):
        dia = "2026-12-26-teologia"
        r = self.responder(self.marcar(self.perguntar("--area", "teologia", dia=dia), "Curta"), dia=dia)
        self.assertEqual((len(r["minhas"]), len(r["copias"])), (1, 2))

    # assumir-copias: teologia não pergunta mais o que é do autor (decisão de 26/12/2026)

    def test_assumir_copias_dispensa_a_pergunta(self):
        codigo, saida = self.rodar("assumir-copias", "--pasta", "Deus", "--dia", "2026-12-26-teologia")
        self.assertEqual((codigo, json.loads(saida)["copias"]), (0, 3))
        self.assertEqual(self.item("teologia/Deus/Limpa.md")["origem_texto"], "copia")
        self.assertEqual(len(json.loads(self.rodar("proximas", "--area", "teologia")[1])["notas"]), 3)

    def test_assumir_copias_vale_so_para_teologia(self):
        codigo, saida = self.rodar("assumir-copias", "--pasta", "notas")
        self.assertEqual((codigo, json.loads(saida)["copias"]), (1, 0))
        self.assertFalse(any("origem_texto" in i for i in self.itens()))

    def test_assumir_copias_nao_muda_o_que_ja_foi_marcado(self):
        self.responder(self.marcar(self.perguntar(), "Curta"))
        self.assertEqual(self.rodar("assumir-copias", "--pasta", "teologia/Deus")[0], 1)
        self.assertEqual(self.item("teologia/Deus/Limpa.md")["origem_texto"], "minha")

    def test_filtrar_a_area_nao_apaga_os_outros_itens_da_fila(self):
        antes = len(self.itens())
        self.perguntar("--area", "teologia")
        self.assertEqual(len(self.itens()), antes)


if __name__ == "__main__":
    unittest.main()
