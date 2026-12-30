class Node:
    def __init__(self, sum, L, R):
        self.sum = sum
        self.L = L
        self.R = R
        self.left = None
        self.right = None

class SegmentTree:
    
    def __init__(self, nums: List[int]):
        self.root = self.build(nums = nums, L = 0, R = len(nums) - 1)

    def build(self, nums, L, R):
        if L == R:
            return Node(nums[L], L, L)
        M = (L + R) // 2
        root = Node(sum = 0, L = L, R = R)
        root.left = self.build(nums = nums, L = L, R = M)
        root.right = self.build(nums = nums, L = M + 1, R = R)
        root.sum = root.left.sum + root.right.sum
        return root
    
    def update(self, index: int, val: int) -> None:
        self.update_helper(node = self.root, index = index, val = val)

    def update_helper(self, node, index, val):
        if node.L == node.R:
            node.sum = val
            return
        M = (node.L + node.R) // 2
        if index <= M:
            self.update_helper(node = node.left, index = index, val = val)
        else:
            self.update_helper(node = node.right, index = index, val = val)
        node.sum = node.left.sum + node.right.sum
    
    def query(self, L: int, R: int) -> int:
        return self.query_helper(node = self.root, L = L, R = R)
    
    def query_helper(self, node, L, R):
        if L <= node.L and node.R <= R:
            return node.sum
        if node.R < L or node.L > R:
            return 0
        return self.query_helper(node.left, L, R) + self.query_helper(node.right, L, R)


