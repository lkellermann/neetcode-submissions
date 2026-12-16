from typing import List


class Node:
    def __init__(self, total, L, R):  # NOSONAR
        self.sum = total  # Sum of provided range.
        self.L = L  # Left boundary index.
        self.R = R  # Right boundary index.
        self.left = None  # Left child node (which is handled as a root of a subtree).
        self.right = None  # Right child node (which is handled as a root of a subtree).


class SegmentTree:
    def __init__(self, nums: List[int]):
        self.root = self._build(nums, 0, len(nums) - 1)

    def _build(self, nums: List[int], L: int, R: int) -> Node:  # NOSONAR
        # Base case:
        if L == R:
            return Node(nums[L], L, R)

        # M = the middle of the range.
        M = L + (R - L) // 2  # simpler version: M = (L+R) // 2, but with overflow risk.

        # Start with a dummy node,
        # Then, update all values recursively:
        root = Node(0, L, R)
        # Subtree on the left
        root.left = self._build(nums, L, M)
        # Subtree on the right
        root.right = self._build(nums, M + 1, R)
        # Sum of values in the subtree:
        root.sum = root.left.sum + root.right.sum
        return root

    def update(self, index: int, val: int) -> None:
        def helper(root: Node, index: int, val: int):
            if root.L == root.R:
                root.sum = val
                return None
            M = root.L + (root.R - root.L) // 2

            if index > M:
                helper(root.right, index, val)
            else:
                helper(root.left, index, val)
            root.sum = root.left.sum + root.right.sum

        helper(self.root, index, val)

    def query(self, L: int, R: int) -> None:  # NOSONAR
        def helper(root: Node, L: int, R: int):  # NOSONAR
            if root.L > R or L > root.R:
                return 0
            if L <= root.L and root.R <= R:
                return root.sum
            return helper(root.left, L, R) + helper(root.right, L, R)

        return helper(self.root, L, R)
