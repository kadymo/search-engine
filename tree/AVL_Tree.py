class AVLTree:
    def __init__(self):
        self.root = None

    def get_height(self, node):
        if node is None:
            print("Node is None, returning height as -1")
            return -1
        return node.height
        
    def update_height(self, node):
        if node is not None:
            node.height = 1 + max(self.get_height(node.left), self.get_height(node.right))

    def get_balance(self, node):
        if node is None:
            print("Node is None, returning balance as 0")
            return 0
        return self.get_height(node.left) - self.get_height(node.right)

    def rotate_right(self, y):
        new_node = y.left
        sub_tree2 = new_node.right
        new_node.right = y
        y.left = sub_tree2
        self.update_height(y)
        self.update_height(new_node)
        return new_node
    
    def rotate_left(self, x):
        new_node = x.right
        sub_tree2 = new_node.left
        new_node.left = x
        x.right = sub_tree2
        self.update_height(x)
        self.update_height(new_node)
        return new_node