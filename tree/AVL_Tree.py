class AVLTree:
    def __init__(self):
        self.root = None

    def get_height(self, node):
        if node is None:
            return -1
        return node.height
        
    # Additional methods for AVL Tree operations would go here