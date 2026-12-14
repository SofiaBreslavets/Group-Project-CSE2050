class BSTNode:
    def __init__(self, key, value, left=None, right=None):
        """ Initializes a BSTNode, with a key, value, children and weight."""
        self.key = key
        self.value = list(value) if isinstance(value, (list, tuple)) else [value]
        self.left = left
        self.right = right
        self.weight = 1 + self._weight(left) + self._weight(right)
 
    def _weight(self, node):
        """ Returns the weight of the node or 0 when node is None"""
        return node.weight if node is not None else 0
 
    def _update_weight(self):
        """ Updates the weight of the node, counting its children"""
        self.weight = 1 + self._weight(self.left) + self._weight(self.right)

    def _height(self, node):
        """Returns the height of a node or 0 when node is None."""
        if node is None:
            return 0
        return 1 + max(
            self._height(node.left),
            self._height(node.right)
        )

    def _rebalance(self):
        """Restores AVL balance and returns the root of this subtree."""
        self._update_weight()
        left_height = self._height(self.left)
        right_height = self._height(self.right)

        if left_height - right_height > 1:
            if self._height(self.left.left) < self._height(self.left.right):
                self.left = self.left.rotate_left()
            return self.rotate_right()

        if right_height - left_height > 1:
            if self._height(self.right.right) < self._height(self.right.left):
                self.right = self.right.rotate_right()
            return self.rotate_left()

        left_weight = self._weight(self.left)
        right_weight = self._weight(self.right)
        if left_weight >= 4 and left_weight >= 4 * right_weight:
            if self.left is not None and self._height(self.left.left) < self._height(self.left.right):
                self.left = self.left.rotate_left()
            return self.rotate_right()
        if right_weight >= 4 and right_weight >= 4 * left_weight:
            if self.right is not None and self._height(self.right.right) < self._height(self.right.left):
                self.right = self.right.rotate_right()
            return self.rotate_left()

        return self
 
    def get(self, key):
        """ Returns the node with the given key or raises an error if it is not found"""
        if key == self.key:
            return self
 
        if key < self.key:
            if self.left is None:
                raise KeyError(key)
            return self.left.get(key)
 
        if self.right is None:
            raise KeyError(key)
        return self.right.get(key)
 
    def floor(self, key):
        """ Returns the the node with the largest key, that is less or equal to the given key or None if does not exist"""
        if self.key == key:
            return self
 
        if key < self.key:
            if self.left is None:
                return None
            return self.left.floor(key)
 
        if self.right is None:
            return self
 
        result = self.right.floor(key)
        return result if result is not None else self
 
    def ceil(self, key):
        """Returns the node with the smallest key that is greater or equal to the given key or None if doesn't exist"""
        if self.key == key:
            return self
 
        if key > self.key:
            if self.right is None:
                return None
            return self.right.ceil(key)
 
        if self.left is None:
            return self
 
        result = self.left.ceil(key)
        return result if result is not None else self
 
    def put(self, key, value):
        """ Inserts a new node with the given key and value, or updates a value of the existing node. Returns the rooot of the subtree after the node is inserted."""
        if key == self.key:
            if isinstance(value, (list, tuple)):
                self.value.extend(value)
            else:
                self.value.append(value)
            return self                      

        if key < self.key:
            if self.left is None:
                self.left = BSTNode(key, value)
            else:
                self.left = self.left.put(key, value)
        else:
            if self.right is None:
                self.right = BSTNode(key, value)
            else:
                self.right = self.right.put(key, value)

        return self._rebalance()
 
    def remove(self, key):
        """ Removes the node with the given key. Returns the root of the subtree after the node is removed"""
        if key < self.key:
            if self.left is None:
                raise KeyError(key)
            self.left = self.left.remove(key)
 
        elif key > self.key:
            if self.right is None:
                raise KeyError(key)
            self.right = self.right.remove(key)
 
        else:
            # C1: no children
            if self.left is None and self.right is None:
                return None
            
            # C2: only right child
            if self.left is None:
                return self.right._rebalance() if self.right is not None else None
            
            # C3: only left child
            if self.right is None:
                return self.left._rebalance() if self.left is not None else None
            
            # C4: two children
            suc = self.right
            while suc.left is not None:
                suc = suc.left
            self.key = suc.key
            self.value = list(suc.value)
            self.right = self.right.remove(suc.key)

        return self._rebalance()
 

    def rotate_left(self, parent=None):
        """ Rotates to the left, reattaches the parent and returns the new root"""
        new_root = self.right
        if new_root is None:
            return self
        self.right = new_root.left
        new_root.left = self
        self._update_weight()              
        new_root._update_weight()
        if parent is not None:
            if parent.left is self:
                parent.left = new_root
            else:
                parent.right = new_root
        return new_root
 
    def rotate_right(self, parent=None):
        """Rotates to the right, reattaches the parent and returns the new root."""
        new_root = self.left
        if new_root is None:
            return self
        self.left = new_root.right
        new_root.right = self
        self._update_weight()
        new_root._update_weight()
        if parent is not None:
            if parent.left is self:
                parent.left = new_root
            else:
                parent.right = new_root
        return new_root
