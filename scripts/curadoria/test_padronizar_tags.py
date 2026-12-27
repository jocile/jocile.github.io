"""Testes do padronizar_tags.py. Rodar: python -m unittest discover -s scripts/curadoria"""
import unittest

from padronizar_tags import nova_tag, padronizar


class NovaTag(unittest.TestCase):
    def test_grafia_e_hierarquia(self):
        for velha, nova in {
            "Lógica": "logica",
            "Bíblia/Apocalipse": "biblia/apocalipse",
            "programador/Python/POO": "python/poo",
            "programador/python/poo /": "python/poo",
            "programador/desafios": "programacao/desafios",
            "sqlite": "banco-de-dados/sqlite",
            "python/flask": "python/flask",
        }.items():
            self.assertEqual(nova_tag(velha), nova)

    def test_prefixo_so_vale_em_segmento_inteiro(self):
        self.assertEqual(nova_tag("programador-sistemas/aulas/uc1"), "programador-sistemas/aulas/uc1")

    def test_lixo_sai(self):
        self.assertIsNone(nova_tag("fff88f"))

    def test_rodar_de_novo_nao_muda(self):
        for t in ("css", "projeto", "programador", "sql", "Exercício"):
            self.assertEqual(nova_tag(nova_tag(t)), nova_tag(t))


class Padronizar(unittest.TestCase):
    def test_lista_mantem_o_resto_e_junta_repetidas(self):
        texto = "---\ntitle: A\ntags:\n  - Python\n  - programador/python\n  - lógica\ndraft: false\n---\nCorpo\n"
        novo, _ = padronizar(texto)
        self.assertEqual(novo, "---\ntitle: A\ntags:\n  - python\n  - logica\ndraft: false\n---\nCorpo\n")

    def test_lista_sem_recuo_e_crlf(self):
        novo, _ = padronizar("---\r\ntags:\r\n- css\r\n---\r\nx\r\n")
        self.assertEqual(novo, "---\r\ntags:\r\n- webdesign/css\r\n---\r\nx\r\n")

    def test_arquivo_com_bom(self):
        self.assertEqual(padronizar("\ufeff---\ntags:\n- Lógica \n---\nx\n")[0],
                         "\ufeff---\ntags:\n- logica\n---\nx\n")

    def test_linha_unica(self):
        self.assertEqual(padronizar("---\ntags: [excalidraw, Lógica]\n---\n")[0],
                         "---\ntags: [excalidraw, logica]\n---\n")

    def test_so_maiuscula_fica_como_esta(self):
        texto = "---\ntags:\n  - Python\n---\n"
        self.assertEqual(padronizar(texto), (texto, []))

    def test_corpo_troca_so_tag_hierarquica_fora_de_codigo(self):
        texto = ("---\ntitle: A\n---\n#programador/Python\n#programador #fff88f\n"
                 "```python\n#programador/python\n```\n[x](https://a.b/#programador/python)\n")
        self.assertEqual(padronizar(texto)[0], texto.replace("#programador/Python", "#python"))

    def test_sem_frontmatter_ou_sem_tags(self):
        for texto in ("# Título\n", "---\ntitle: A\n---\n", "---\ntags:\n---\n", "---\ntags:\n  -\n---\n"):
            self.assertEqual(padronizar(texto), (texto, []))


if __name__ == "__main__":
    unittest.main()
