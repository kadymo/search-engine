from tree.AVL_Tree import AVLTree
from tree.TermNode import TermNode
from hash.hashmap import HashMap
from utils.hash_functions import hash_string, hash_integer

class BookIndex:
    def __init__(self):
        # Estrutura principal
        self.tree_terms = AVLTree()
        
        # Tabela Hash (1:1): Term (str) -> TermNode
        self.ht_terms = HashMap(size=31, hash_function=hash_string)

        # Tabela Hash (1:N): Page (int) -> Lista de TermNode
        self.ht_pages = HashMap(size=31, hash_function=hash_integer)

    def _rebuild_hash_tables(self):
        self.ht_terms = HashMap(size=31, hash_function=hash_string)
        self.ht_pages = HashMap(size=31, hash_function=hash_integer)

        for term_node in self.tree_terms.in_order():
            self.ht_terms.insert(term_node.key, term_node)

            for page_node in term_node.tree_pages.in_order():
                terms_list = self.ht_pages.search(page_node.key)
                if terms_list is None:
                    self.ht_pages.insert(page_node.key, [term_node])
                else:
                    terms_list.append(term_node)
    
    def insert_term(self, term: str) -> TermNode:
        existing_node = self.ht_terms.search(term)
        if existing_node is not None:
            return existing_node
        
        new_node = TermNode(term)
        self.tree_terms.insert(new_node)
        self.ht_terms.insert(term, new_node)
        return new_node
    
    def insert_page(self, term: str, page: int):
        # Garante que o termo existe
        term_node = self.insert_term(term)

        # Insere a página na AVL de páginas do termo
        term_node.tree_pages.insert(page)

        # Sincroniza a Tabela Hash
        terms_list = self.ht_pages.search(page)
        if terms_list is None:
            self.ht_pages.insert(page, [term_node])
        else:
            if term_node not in terms_list:
                terms_list.append(term_node)

    def remove_term(self, term: str) -> bool:
        term_node = self.ht_terms.search(term)
        if term_node is None:
            return False

        self.tree_terms.remove(term)
        self._rebuild_hash_tables()
        return True

    def remove_page_from_term(self, term: str, page: int) -> bool:
        term_node = self.ht_terms.search(term)
        if term_node is None or term_node.tree_pages.search(page) is None:
            return False

        term_node.tree_pages.remove(page)

        terms_list = self.ht_pages.search(page)
        if terms_list is not None:
            if term_node in terms_list:
                terms_list.remove(term_node)

            if not terms_list:
                self.ht_pages.remove(page)

        return True

    def remove_page_from_book(self, page: int) -> bool:
        terms_list = self.ht_pages.search(page)
        if terms_list is None:
            return False

        for term_node in list(terms_list):
            self.remove_page_from_term(term_node.key, page)

        return self.ht_pages.search(page) is None

    def rename_term(self, old_term: str, new_term: str) -> bool:
        old_node = self.ht_terms.search(old_term)
        if old_node is None or self.ht_terms.search(new_term) is not None:
            return False

        pages = [page_node.key for page_node in old_node.tree_pages.in_order()]

        self.remove_term(old_term)
        self.insert_term(new_term)

        for page in pages:
            self.insert_page(new_term, page)

        return True

    def search_prefix(self, prefix: str) -> list[TermNode]:
        result = []
        if not prefix: return result

        prefix_lower = prefix.lower()
        prefix_len = len(prefix_lower)

        def _collect(node):
            if node is None: return
            node_key_lower = node.key.lower()
            key_prefix = node_key_lower[:prefix_len]

            # Se a chave do nó (ou seus ancestrais) puderem conter termos >= prefixo
            # Visita o filho esquerdo
            if key_prefix >= prefix_lower:
                _collect(node.left)
            
            # Se a chave do nó começa com o prefixo, adiciona à lista
            if node_key_lower.startswith(prefix_lower):
                result.append(node)
            
            # Se a chave do nó (ou seus ancestrais) puderem conter termos <= prefixo
            # Visita o filho direito
            if key_prefix <= prefix_lower:
                _collect(node.right)
        
        _collect(self.tree_terms.root)
        return result
    
    def get_most_frequent_term(self) -> tuple[TermNode, int] | None:
        if self.tree_terms.root is None:
            return None
        most_frequent_node = None
        max_pages = -1

        for node in self.tree_terms.in_order():
            # In-Order garante ordem alfabética
            num_pages = len(node.tree_pages)

            # Garante que em caso de empate a ordem seja mantida
            if num_pages > max_pages:
                max_pages = num_pages
                most_frequent_node = node
        
        if most_frequent_node is None or max_pages == 0:
            return None
        
        return (most_frequent_node, max_pages)
    
    def format_page_ranges(self, pages: list[int]) -> str:
        if not pages:
            return ""
        
        ranges = []
        start = pages[0]
        end = pages[0]
        
        for p in pages[1:]:
            # Verifica se a página atual é consecutiva à faixa
            if p == end + 1:
                end = p
            else:
                # Encerra a faixa anterior
                if start == end:
                    ranges.append(str(start))
                else:
                    ranges.append(f"{start} - {end}")
                start = p
                end = p
        # Adiciona a última faixa
        if start == end:
            ranges.append(str(start))
        else:
            ranges.append(f"{start} - {end}")

        return ", ".join(ranges)

    def display_index(self):
        print("Book Index\n")
        print(f"{'Term':<22}Pages\n")
        
        for term_node in self.tree_terms.in_order():
            pages_list = [p_node.key for p_node in term_node.tree_pages.in_order()]
            formatted_pages = self.format_page_ranges(pages_list)
            print(f"{term_node.key:<22}{formatted_pages}")
