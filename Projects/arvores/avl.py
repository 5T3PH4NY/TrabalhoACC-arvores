class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None
        self.height = 0

class AVL:
    def __init__(self):
        self.root = None
        self.rotations = 0

    def _height(self, node):
        return node.height if node else -1

    def _update_height(self, node):
        node.height = 1 + max(
            self._height(node.left),
            self._height(node.right)
        )

    def _balance_factor(self, node):
        return self._height(node.left) - self._height(node.right)

    def _rotate_right(self, node):
        child = node.left
        node.left = child.right
        child.right = node

        self._update_height(node)
        self._update_height(child)

        self.rotations += 1
        return child

    def _rotate_left(self, node):
        child = node.right
        node.right = child.left
        child.left = node

        self._update_height(node)
        self._update_height(child)

        self.rotations += 1
        return child

    def _rebalance(self, node):
        self._update_height(node)
        balance = self._balance_factor(node)

        if balance > 1:
            if self._balance_factor(node.left) < 0:
                node.left = self._rotate_left(node.left)
            return self._rotate_right(node)

        if balance < -1:
            if self._balance_factor(node.right) > 0:
                node.right = self._rotate_right(node.right)
            return self._rotate_left(node)

        return node

    def _insert_node(self, node, data):
        if node is None:
            return Node(data)

        if data < node.data:
            node.left = self._insert_node(node.left, data)
        else:
            node.right = self._insert_node(node.right, data)

        return self._rebalance(node)

    def _delete_node(self, node, target):
        if node is None:
            return None

        if target < node.data:
            node.left = self._delete_node(node.left, target)

        elif target > node.data:
            node.right = self._delete_node(node.right, target)

        else:
            if node.left is None:
                return node.right

            if node.right is None:
                return node.left
            successor = node.right
            while successor.left:
                successor = successor.left

            node.data = successor.data
            node.right = self._delete_node(node.right, successor.data)

        return self._rebalance(node)

    def insert(self, data):
        self.root = self._insert_node(self.root, data)

    def delete(self, target):
        self.root = self._delete_node(self.root, target)

    def search(self, target):
        current = self.root

        while current is not None:
            if target == current.data:
                return current

            if target < current.data:
                current = current.left
            else:
                current = current.right

        return None

    def min(self):
        if self.root is None:
            return None

        current = self.root
        while current.left:
            current = current.left

        return current.data

    def max(self):
        if self.root is None:
            return None

        current = self.root
        while current.right:
            current = current.right

        return current.data

    def inorder(self):
        result = []
        stack = []
        current = self.root

        while current is not None or stack:
            while current is not None:
                stack.append(current)
                current = current.left

            current = stack.pop()
            result.append(current.data)
            current = current.right

        return result

    def height(self):
        return self._height(self.root)