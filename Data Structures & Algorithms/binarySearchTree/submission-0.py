class TreeNode:
    def __init__(self, key: int, val: int):
        self.key = key
        self.val = val
        self.left = None
        self.right = None

# Implementing bST
class TreeMap:
    
    def __init__(self):
        self.root = None


    def insert(self, key: int, val: int) -> None:
        new = TreeNode(key, val)
        if self.root is None:
            self.root = new
            return

        current = self.root
        
        while True:
            if key < current.key:
                if current.left is None:
                    current.left = new
                    return
                current = current.left
            elif key > current.key:
                if current.right is None:
                    current.right = new
                    return
                current = current.right
            else:
                current.val = val
                return

    def get(self, key: int) -> int:
        current = self.root
        while current is not None:
            if key < current.key:
                current = current.left
            elif key > current.key:
                current = current.right
            else:
                return current.val
        return -1
            
    def getMin(self) -> int:
        current = self._find_min(self.root)
        if current is not None:
            return current.val
        return -1


    def getMax(self) -> int:
        current = self._find_max(self.root)
        if current is not None:
            return current.val
        return -1


    def remove(self, key: int) -> None:
        
        def remove_helper(curr: TreeNode, key: int) -> TreeNode:
            if curr is None:
                return None
            
            if key > curr.key:
                curr.right = remove_helper(curr.right, key)
            elif key < curr.key:
                curr.left = remove_helper(curr.left, key)
            else:
                if curr.left is None:
                    return curr.right
                elif curr.right is None:
                    return curr.left
                else:
                    min_node = self._find_min(curr.right)
                    curr.key = min_node.key
                    curr.val = min_node.val
                    curr.right = remove_helper(curr.right, min_node.key)
            return curr
        self.root = remove_helper(self.root, key)


    def getInorderKeys(self) -> List[int]:
        result = []
        def in_order_traversal(root: TreeNode, result: list[int]) -> None:
            if root is not None:
                in_order_traversal(root.left, result)
                result.append(root.key)
                in_order_traversal(root.right, result)
        
        in_order_traversal(self.root, result)
        return result

    def _find_min(self, node: TreeNode):
        while node and node.left:
            node = node.left
        return node
    
    def _find_max(self, node: TreeNode):
        while node and node.right:
            node = node.right
        return node

