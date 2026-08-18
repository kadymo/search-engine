import re

def tokenize(text: str) -> list[str]:
    """
    Normaliza o texto em minúsculas e remove pontuações,
    retornando a lista de tokens (palavras).
    """
    if not text:
        return []
    # Converte para minúsculas e encontra todas as palavras
    words = re.findall(r'\b\w+\b', text.lower())
    return words
