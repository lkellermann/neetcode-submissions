class Solution:
    def rob(self, nums: List[int]) -> int:
        one_before, two_before = 0, 0
        for num in nums:
            curr_max = max(num + two_before, one_before)
            two_before = one_before
            one_before = curr_max
        return curr_max