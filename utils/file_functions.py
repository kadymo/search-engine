from BookIndex import BookIndex
import csv

def export_index_to_file(book_index: BookIndex, filepath: str) -> bool:
    try:
        with open(filepath, 'w', encoding='utf-8', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(["termo", "pagina"])  
            for term_node in book_index.tree_terms.in_order():
                for page_node in term_node.tree_pages.in_order():
                    writer.writerow([term_node.key, page_node.key])
        return True
    except Exception as e:
        print(f"Erro: {e}")
        return False

def import_index_from_file(filepath: str) -> BookIndex:
    new_index = BookIndex()
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            reader = csv.reader(f)
            next(reader, None)  # pula cabeçalho
            for term, page in reader:
                new_index.insert_page(term.strip(), int(page.strip()))
    except Exception as e:
        print(f"Erro: {e}")
    return new_index