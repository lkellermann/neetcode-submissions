class Solution:
    def rob(self, nums: List[int]) -> int:
        one_before, two_before = 0, 0
        for n in nums:
            curr = max(n + two_before, one_before)
            two_before = one_before
            one_before = curr
        return curr
            #[ 2, 3, 5, 9]