class AVLTree:
    def __init__(self):
        self.root = None

    def get_height(self, node):
        if node is None:
            return -1
        return node.height
        
    def update_height(self, node):
        if node is not None:
            node.height = 1 + max(self.get_height(node.left), self.get_height(node.right))