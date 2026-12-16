class Node:
    def __init__(self, total, L, R):
        self.sum = total
        self.L = L
        self.R = R
        self.left = None
        self.right = None

class SegmentTree:
    
    def __init__(self, nums: List[int]):
        self.root = self._build(nums, 0, len(nums) - 1)

    
    def update(self, index: int, val: int) -> None:
        self._update_helper(self.root, index, val)

    
    def query(self, L: int, R: int) -> int:
        return self._query_helper(self.root, L, R)

    def _build(self, nums, L, R):

        if L == R:
            return Node(nums[L], L, R)

        M = L + (R-L) // 2 # (L + R) // 2 ## 
 
        root = Node(0, L, R)

        root.left = self._build(nums, L, M)
        root.right = self._build(nums, M+1, R)
        root.sum = root.left.sum + root.right.sum

        return root

    def _update_helper(self, root, index, val):
        if root.L == root.R:
            root.sum = val
            return
        M = (root.L + root.R) // 2

        if index > M:
            self._update_helper(root.right, index, val)
        else:
            self._update_helper(root.left, index, val)
        root.sum = root.left.sum + root.right.sum

    def _query_helper(self, root, L, R):
        if root.L > R or L > root.R:
            return 0
        if L <= root.L and root.R <= R:
            return root.sum
        return self._query_helper(root.left, L, R) + self._query_helper(root.right, L, R)



