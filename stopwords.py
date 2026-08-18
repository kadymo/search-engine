from hash_table.hash_table import HashSet

DEFAULT_STOPWORDS = (
    "de", "a", "o", "que", "e", "do", "da", "em", "um", "para", "com", "não", "uma",
    "os", "no", "se", "na", "por", "mais", "as", "dos", "como", "mas", "ao", "ele",
    "das", "à", "seu", "sua", "ou", "quando", "muito", "nos", "já", "eu", "também",
    "só", "pelo", "pela", "até", "isso", "ela", "entre", "depois", "sem", "mesmo",
    "aos", "seus", "quem", "nas", "me", "esse", "eles", "você", "essa", "num", "nem",
    "suas", "meu", "às", "minha", "têm", "numa", "pelos", "elas", "qual", "nós",
    "vos", "lhes", "meus", "minhas", "teu", "tua", "teus", "tuas", "nosso", "nossa",
    "nossos", "nossas", "dela", "delas", "esta", "estes", "estas", "isto"
)

class StopWords:
    """
    Estrutura para armazenar e consultar rapidamente o conjunto de palavras
    comuns (stopwords) a serem descartadas no processamento de consultas e indexação.
    """
    def __init__(self, custom_words: list[str] = None):
        self._words = HashSet()
        words_to_add = custom_words if custom_words is not None else DEFAULT_STOPWORDS
        for w in words_to_add:
            clean_w = w.strip().lower()
            if clean_w:
                self._words.add(clean_w)

    def is_common(self, word: str) -> bool:
        """
        Verifica se a palavra pertence ao conjunto de stopwords.
        A consulta é case-insensitive.
        """
        if not word:
            return False
        return word.strip().lower() in self._words

    def __contains__(self, word: str) -> bool:
        return self.is_common(word)

    def __len__(self) -> int:
        return len(self._words)

    def __repr__(self) -> str:
        return f"StopWords(total={len(self._words)})"
