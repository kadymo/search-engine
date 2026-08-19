from dataclasses import dataclass

from article import Article


@dataclass
class SearchResult:
    """
    Representa um artigo encontrado e sua pontuação de relevância.
    """

    article: Article
    score: float
