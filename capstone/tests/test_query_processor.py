import unittest

from query_processor import QueryProcessor
from stopwords import StopWords


class TestQueryProcessor(unittest.TestCase):
    def setUp(self):
        self.processor = QueryProcessor()

    def test_process_query_removes_stopwords(self):
        query = "O que acontece se eu não pagar a matrícula em dia?"
        expected = ["acontece", "pagar", "matrícula", "dia"]

        self.assertEqual(self.processor.process(query), expected)

    def test_process_query_reuses_tokenization(self):
        query = "MATRÍCULA, prazo; matrícula!"
        expected = ["matrícula", "prazo"]

        self.assertEqual(self.processor.process(query), expected)

    def test_process_query_removes_duplicates_and_preserves_order(self):
        query = "prazo matrícula prazo artigo matrícula"
        expected = ["prazo", "matrícula", "artigo"]

        self.assertEqual(self.processor.process(query), expected)

    def test_empty_query_returns_empty_list(self):
        self.assertEqual(self.processor.process(""), [])
        self.assertEqual(self.processor.process("!!! ???"), [])

    def test_query_with_only_stopwords_returns_empty_list(self):
        query = "O que de em para com não se"

        self.assertEqual(self.processor.process(query), [])

    def test_custom_stopwords_are_used(self):
        custom_stopwords = StopWords(custom_words=["de", "foo", "bar"])
        processor = QueryProcessor(stopwords=custom_stopwords)

        query = "foo matrícula de bar matrícula"

        self.assertEqual(processor.process(query), ["matrícula"])

    def test_domain_words_are_preserved(self):
        query = "matrícula graduação artigo prazo"

        self.assertEqual(
            self.processor.process(query),
            ["matrícula", "graduação", "artigo", "prazo"],
        )

    def test_query_processor_repr(self):
        repr_str = repr(self.processor)

        self.assertIn("QueryProcessor", repr_str)
        self.assertIn("stopwords=", repr_str)


if __name__ == "__main__":
    unittest.main()
