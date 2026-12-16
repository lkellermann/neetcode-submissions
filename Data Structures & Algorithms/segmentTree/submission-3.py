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


    def update_helper(self, node, index, val):
        if node.L == node.R:
            node.sum = val
            return
        
        M = (node.L+node.R) // 2

        if index > M:
            self.update_helper(node.right, index, val)
        else:
            self.update_helper(node.left, index, val)

        node.sum = node.left.sum + node.right.sum

    def query_helper(self, node, L, R):
        if node.L >= L and node.R <= R:
            return node.sum
        
        if node.L > R or node.R < L:
            return 0
        
        return self.query_helper(node.left, L, R) + self.query_helper(node.right, L, R)


    def build(self, nums, L, R):

        if L == R:
            return Node(nums[L], L, L)
        
        M = (L + R) // 2

        root = Node(0, L, R)
        root.left = self.build(nums, L, M)
        root.right = self.build(nums, M+1, R)
        root.sum = root.left.sum + root.right.sum
        return root

