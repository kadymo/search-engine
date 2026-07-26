from tree.AVL_Tree import AVLTree

class TermNode:
    
    def __init__(self, termo: str):
        self.key = termo                   
        self.paginas_tree = AVLTree()        # Referência para a árvore de páginas (Inicia vazia)
        self.value = self.paginas_tree       
        self.height = 0                      
        self.left = None                     
        self.right = None                    