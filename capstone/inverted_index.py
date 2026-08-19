from article import Article
from hash_table.hash_table import HashMap, HashSet
from stopwords import StopWords


class InvertedIndex:
    """
    Indexa termos relevantes e relaciona cada termo aos artigos onde ocorre.
    """

    def __init__(self):
        self._postings = HashMap()

    def build(self, articles: HashMap, stopwords: StopWords) -> None:
        """
        Constrói o índice percorrendo cada artigo e seus tokens uma única vez.
        """
        self._postings = HashMap()

        for article in articles.values():
            for token in article.tokens():
                if stopwords.is_common(token):
                    continue

                postings = self._postings.get(token)
                if postings is None:
                    postings = HashSet()
                    self._postings[token] = postings

                postings.add(article.id)

    def get_postings(self, word: str) -> HashSet:
        """
        Retorna os IDs dos artigos associados ao termo informado.

        Termos ausentes retornam um HashSet vazio, sem lançar KeyError.
        """
        if not word:
            return HashSet()

        normalized_word = word.strip().lower()
        return self._postings.get(normalized_word, HashSet())
