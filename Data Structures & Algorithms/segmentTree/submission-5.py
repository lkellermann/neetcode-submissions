class Node:
    def __init__(self, sum, L, R):
        self.sum = sum
        self.L = L
        self.R = R
        self.left = None
        self.right = None

class SegmentTree:
    
    def __init__(self, nums: List[int]):
        self.root = self.build(nums, L = 0, R = len(nums) - 1)

    
    def update(self, index: int, val: int) -> None:
        self.update_helper(self.root, index, val)

    
    def query(self, L: int, R: int) -> int:
        return self.query_helper(self.root, L, R)
    
    def build(self, nums, L, R):
        if L == R:
            return Node(nums[L], L, L)
        
        M = (L + R) // 2

        node = Node(0, L, R)

        node.left = self.build(nums, L, M)
        node.right = self.build(nums, M + 1, R)

        node.sum = node.left.sum + node.right.sum

        return node

    def update_helper(self, node, index, value):
        if node.L == node.R:
            node.sum = value
            return
        M = (node.L + node.R) // 2

        if index > M:
            self.update_helper(node.right, index, value)
        else:
            self.update_helper(node.left, index, value)
        
        node.sum = node.left.sum + node.right.sum
    
    def query_helper(self, node, L, R):
        if L <= node.L and R >= node.R:
            return node.sum
        
        if L > node.R or R < node.L:
            return 0
        return self.query_helper(node.left, L, R) + self.query_helper(node.right, L, R)
        