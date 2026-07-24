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

    def balance(self, node):
        balance_factor = self.get_balance(node)
        # caso 1: desbalanceamento na esquerda
        if balance_factor > 1:
            if self.get_balance(node.left) < 0:
                node.left = self.rotate_left(node.left)
            return self.rotate_right(node)
        # caso 2: desbalanceamento na direita
        if balance_factor < -1:
            if self.get_balance(node.right) > 0:
                node.right = self.rotate_right(node.right)
            return self.rotate_left(node)
        return node

    def insert(self, key, value):
        self.root = self._insert(self.root, key, value)

    def _insert(self, node, key, value):
        if node is None:
            return Node(key, value)

        if key < node.key:
            node.left = self._insert(node.left, key, value)
        elif key > node.key:
            node.right = self._insert(node.right, key, value)
        else:
            node.value = value  # Chave já existe, atualiza o valor

        self.update_height(node)
        return self.balance(node)