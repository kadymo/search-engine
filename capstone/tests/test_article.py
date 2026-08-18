import unittest
from article import Article
from text_utils import tokenize

class TestArticle(unittest.TestCase):
    def test_tokenize_normalization(self):
        text = "O aluno (regular) NÃO pagou a matrícula em dia: R$ 100,00! 'Atenção'."
        tokens = tokenize(text)
        expected = ["o", "aluno", "regular", "não", "pagou", "a", "matrícula", "em", "dia", "r", "100", "00", "atenção"]
        self.assertEqual(tokens, expected)

    def test_tokenize_empty(self):
        self.assertEqual(tokenize(""), [])
        self.assertEqual(tokenize("!!! ??? :::"), [])

    def test_article_creation(self):
        art = Article(
            id=1,
            section_title="Da Matrícula",
            number="Art. 1º",
            text="A matrícula deve ser efetuada no prazo regimental."
        )
        self.assertEqual(art.id, 1)
        self.assertEqual(art.section_title, "Da Matrícula")
        self.assertEqual(art.number, "Art. 1º")
        self.assertEqual(art.text, "A matrícula deve ser efetuada no prazo regimental.")

    def test_article_tokens_delegation(self):
        art = Article(
            id=2,
            section_title="Dos Deveres",
            number="Art. 15",
            text="São deveres do discente: respeitar docentes (e funcionários), não faltar."
        )
        tokens = art.tokens()
        expected = ["são", "deveres", "do", "discente", "respeitar", "docentes", "e", "funcionários", "não", "faltar"]
        self.assertEqual(tokens, expected)

    def test_article_repr(self):
        art = Article(
            id=3,
            section_title="Das Penalidades",
            number="Art. 42",
            text="O descumprimento de prazos implicará em suspensão temporária do aluno."
        )
        repr_str = repr(art)
        self.assertIn("Art. 42", repr_str)
        self.assertIn("Das Penalidades", repr_str)

    def test_multiple_sample_articles(self):
        art1 = Article(id=1, section_title="Avisos", number="Art. 1", text="Texto simples.")
        art2 = Article(id=2, section_title="Regras", number="Art. 2", text="Regra (com parênteses e \"aspas\").")
        art3 = Article(id=3, section_title="Taxas", number="Art. 3", text="Valores: 50% de desconto para pagamentos até 10/05.")

        self.assertEqual(art1.tokens(), ["texto", "simples"])
        self.assertEqual(art2.tokens(), ["regra", "com", "parênteses", "e", "aspas"])
        self.assertEqual(art3.tokens(), ["valores", "50", "de", "desconto", "para", "pagamentos", "até", "10", "05"])

if __name__ == "__main__":
    unittest.main()
