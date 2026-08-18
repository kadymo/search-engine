from dataclasses import dataclass
from text_utils import tokenize

@dataclass
class Article:
    id: int
    section_title: str
    number: str
    text: str

    def tokens(self) -> list[str]:
        """
        Retorna a lista de tokens do texto do artigo.
        """
        return tokenize(self.text)

    def __repr__(self) -> str:
        snippet = self.text[:60] + "..." if len(self.text) > 60 else self.text
        return (
            f"Article(id={self.id}, number='{self.number}', "
            f"section_title='{self.section_title}', text='{snippet}')"
        )
