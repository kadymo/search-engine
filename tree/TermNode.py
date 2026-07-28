from tree.Node import Node
from tree.AVL_Tree import AVLTree

class TermNode(Node):
    def __init__(self, termo: str):
        super().__init__(key=termo, value=AVLTree())

    @property
    def tree_pages(self) -> AVLTree:
        return self.value

    @tree_pages.setter
    def tree_pages(self, tree: AVLTree):
        self.value = tree
