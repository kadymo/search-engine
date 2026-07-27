from tree.Node import Node
from tree.AVL_Tree import AVLTree

class TermNode(Node):
    def __init__(self, termo: str):
        super().__init__(key=termo, value=AVLTree())

    @property
    def paginas_tree(self) -> AVLTree:
        return self.value

    @paginas_tree.setter
    def paginas_tree(self, tree: AVLTree):
        self.value = tree