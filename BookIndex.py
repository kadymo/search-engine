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
        