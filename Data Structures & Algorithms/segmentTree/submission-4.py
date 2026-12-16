class Node:
    def __init__(self, sum, L, R):
        self.sum = sum
        self.L = L
        self.R = R
        self.left = None
        self.right = None

class SegmentTree:
    
    def __init__(self, nums: List[int]):
        self.root = self._build(nums = nums, L = 0, R = len(nums) - 1)

    
    def update(self, index: int, val: int) -> None:
        self._update_helper(self.root, index, val)

    
    def query(self, L: int, R: int) -> int:
        return self._query_helper(self.root, L, R)

    
    def _build(self, nums, L, R):

        if L == R:
            return Node(nums[L], L, L)
        
        M = (L + R) // 2

        node = Node(0, L, R)
        node.left = self._build(nums, L, M)
        node.right = self._build(nums, M+1, R)

        node.sum = node.left.sum + node.right.sum
        return node

    def _update_helper(self, node, index, val):        
        if node.L == node.R:
            node.sum = val
            return
        M = (node.L + node.R) // 2
        if index > M:
            self._update_helper(node.right, index, val )
        else:
            self._update_helper(node.left, index, val)
        node.sum = node.left.sum + node.right.sum
    
    def _query_helper(self, node, L, R):
         
        if L <= node.L and R >= node.R:
            return node.sum
         
        if L > node.R or R < node.L:
            return 0

        return self._query_helper(node.left, L, R) + self._query_helper(node.right, L, R)
        
        

        

    

