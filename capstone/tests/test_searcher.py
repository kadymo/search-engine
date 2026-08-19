import unittest

from article import Article
from hash_table.hash_table import HashMap
from inverted_index import InvertedIndex
from search_result import SearchResult
from searcher import Searcher
from stopwords import StopWords


class TestSearcher(unittest.TestCase):
    def setUp(self):
        self.articles = HashMap()
        self.articles[1] = Article(
            id=1,
            section_title="Matrícula",
            number="Art. 1",
            text="Matrícula prazo pagamento.",
        )
        self.articles[2] = Article(
            id=2,
            section_title="Matrícula",
            number="Art. 2",
            text="Matrícula prazo.",
        )
        self.articles[3] = Article(
            id=3,
            section_title="Matrícula",
            number="Art. 3",
            text="Matrícula.",
        )

        inverted_index = InvertedIndex()
        inverted_index.build(self.articles, StopWords())
        self.searcher = Searcher(inverted_index)

    def test_search_returns_complete_articles_and_scores(self):
        results = self.searcher.search(
            ["matrícula", "prazo", "pagamento"],
            self.articles,
            threshold=0.5,
        )

        self.assertEqual([result.article.id for result in results], [1, 2])
        self.assertIsInstance(results[0], SearchResult)
        self.assertIs(results[0].article, self.articles[1])
        self.assertEqual(results[0].score, 1.0)
        self.assertAlmostEqual(results[1].score, 2 / 3)

    def test_threshold_is_inclusive(self):
        results = self.searcher.search(
            ["matrícula", "prazo"],
            self.articles,
            threshold=0.5,
        )

        self.assertEqual([result.article.id for result in results], [1, 2, 3])
        self.assertEqual(results[-1].score, 0.5)

    def test_results_are_ordered_by_score_descending(self):
        results = self.searcher.search(
            ["matrícula", "prazo", "pagamento"],
            self.articles,
            threshold=0.0,
        )

        scores = [result.score for result in results]

        self.assertEqual(scores, sorted(scores, reverse=True))

    def test_ties_are_ordered_by_article_number(self):
        results = self.searcher.search(
            ["matrícula", "pagamento"],
            self.articles,
            threshold=0.5,
        )

        self.assertEqual([result.article.number for result in results], ["Art. 1", "Art. 2", "Art. 3"])

    def test_repeated_query_terms_count_only_once(self):
        results = self.searcher.search(
            ["matrícula", "matrícula", "prazo"],
            self.articles,
            threshold=0.5,
        )

        self.assertEqual([result.article.id for result in results], [1, 2, 3])
        self.assertEqual(results[-1].score, 0.5)

    def test_empty_query_returns_empty_list(self):
        self.assertEqual(self.searcher.search([], self.articles), [])

    def test_query_with_only_empty_terms_returns_empty_list(self):
        self.assertEqual(self.searcher.search(["", "   "], self.articles), [])

    def test_no_article_reaches_threshold(self):
        results = self.searcher.search(
            ["matrícula", "prazo", "pagamento", "inexistente"],
            self.articles,
            threshold=0.76,
        )

        self.assertEqual(results, [])


if __name__ == "__main__":
    unittest.main()
