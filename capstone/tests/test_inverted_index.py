import unittest

from article import Article
from hash_table.hash_table import HashMap, HashSet
from inverted_index import InvertedIndex
from stopwords import StopWords


class CountingArticle(Article):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.token_calls = 0

    def tokens(self) -> list[str]:
        self.token_calls += 1
        return super().tokens()


class TestInvertedIndex(unittest.TestCase):
    def setUp(self):
        self.articles = HashMap()
        self.articles[1] = Article(
            id=1,
            section_title="Matrícula",
            number="Art. 1",
            text="A matrícula deve ser paga em dia.",
        )
        self.articles[2] = Article(
            id=2,
            section_title="Penalidades",
            number="Art. 2",
            text="A matrícula atrasada gera multa.",
        )
        self.articles[3] = Article(
            id=3,
            section_title="Prazos",
            number="Art. 3",
            text="O prazo para matrícula termina hoje.",
        )
        self.index = InvertedIndex()
        self.stopwords = StopWords()

    def test_postings_map_and_sets_are_custom_structures(self):
        self.index.build(self.articles, self.stopwords)

        self.assertIsInstance(self.index._postings, HashMap)
        self.assertIsInstance(self.index.get_postings("matrícula"), HashSet)

    def test_build_maps_terms_to_article_ids(self):
        self.index.build(self.articles, self.stopwords)

        self.assertEqual(
            self.index.get_postings("matrícula").to_list(),
            [1, 2, 3],
        )
        self.assertEqual(self.index.get_postings("paga").to_list(), [1])
        self.assertEqual(self.index.get_postings("multa").to_list(), [2])
        self.assertEqual(self.index.get_postings("prazo").to_list(), [3])

    def test_stopwords_are_not_indexed(self):
        self.index.build(self.articles, self.stopwords)

        self.assertEqual(len(self.index.get_postings("a")), 0)
        self.assertEqual(len(self.index.get_postings("em")), 0)
        self.assertEqual(len(self.index.get_postings("para")), 0)

    def test_repeated_term_does_not_duplicate_article_id(self):
        articles = HashMap()
        articles[1] = Article(
            id=1,
            section_title="Multas",
            number="Art. 1",
            text="Multa multa multa.",
        )

        self.index.build(articles, self.stopwords)
        postings = self.index.get_postings("multa")

        self.assertEqual(len(postings), 1)
        self.assertIn(1, postings)

    def test_unknown_term_returns_empty_hash_set(self):
        self.index.build(self.articles, self.stopwords)

        postings = self.index.get_postings("termo-inexistente")

        self.assertIsInstance(postings, HashSet)
        self.assertEqual(len(postings), 0)

    def test_get_postings_is_case_insensitive(self):
        self.index.build(self.articles, self.stopwords)

        self.assertEqual(
            self.index.get_postings("MATRÍCULA").to_list(),
            [1, 2, 3],
        )

    def test_build_tokenizes_each_article_once(self):
        articles = HashMap()
        article_one = CountingArticle(
            id=1,
            section_title="Prazos",
            number="Art. 1",
            text="Prazo para matrícula.",
        )
        article_two = CountingArticle(
            id=2,
            section_title="Multas",
            number="Art. 2",
            text="Multa por atraso.",
        )
        articles[1] = article_one
        articles[2] = article_two

        self.index.build(articles, self.stopwords)

        self.assertEqual(article_one.token_calls, 1)
        self.assertEqual(article_two.token_calls, 1)


if __name__ == "__main__":
    unittest.main()
