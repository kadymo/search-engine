import os
import re
from article import Article
from hash_table.hash_table import HashMap

class RegulationLoader:
    """
    Carrega e parseia arquivos de regulamento no formato estruturado,
    retornando um HashMap[int, Article] indexado por IDs numéricos.
    """
    @staticmethod
    def load(file_path: str) -> HashMap:
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"Arquivo de regulamento não encontrado: '{file_path}'")

        content = None
        for encoding in ["utf-8", "latin1"]:
            try:
                with open(file_path, "r", encoding=encoding) as f:
                    content = f.read()
                break
            except UnicodeDecodeError:
                continue

        if content is None or not content.strip():
            raise ValueError(f"O arquivo de regulamento em '{file_path}' está vazio.")

        articles_map = HashMap()
        current_section_title = "Geral"
        article_id = 1

        # Dividir os blocos delimitados por '#' ou quebras de linha estruturadas
        blocks = re.split(r'(?<=#)|\n\n+', content)

        for raw_block in blocks:
            block = raw_block.strip()
            if not block:
                continue

            # Remove o caractere '#' do final se existir
            if block.endswith('#'):
                block = block[:-1].strip()

            # Identifica cabeçalhos de título de seção (ex: nTitulo 1 NOME DO TITULO)
            match_title = re.match(r'^nTitulo\s+\d*\s*(.*)$', block, re.IGNORECASE | re.DOTALL)
            if match_title:
                title_text = match_title.group(1).strip()
                # Remove quebras de linha internas e espaços duplicados no título
                title_clean = re.sub(r'\s+', ' ', title_text)
                if title_clean:
                    current_section_title = title_clean
                continue

            # Identifica cabeçalhos de artigo (ex: Art 1 Texto do artigo... ou Art 1º ...)
            match_art = re.match(r'^(Art\.?\s*\d+º?)\s*(.*)$', block, re.IGNORECASE | re.DOTALL)
            if match_art:
                art_number = match_art.group(1).strip()
                art_text_raw = match_art.group(2).strip()

                # Limpa espaços duplicados
                art_text_clean = re.sub(r'\s+', ' ', art_text_raw)

                if art_text_clean:
                    article = Article(
                        id=article_id,
                        section_title=current_section_title,
                        number=art_number,
                        text=art_text_clean
                    )
                    articles_map[article_id] = article
                    article_id += 1

        if len(articles_map) == 0:
            raise ValueError(f"Nenhum artigo válido pôde ser extraído do arquivo '{file_path}'.")

        return articles_map
