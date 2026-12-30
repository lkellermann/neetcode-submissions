class Solution:
    def rob(self, nums: List[int]) -> int:
        def helper(nums):
            one_before, two_before = 0, 0
            for n in nums:
                curr_max = max(n + two_before, one_before)
                two_before = one_before
                one_before = curr_max
            return one_before
        
        return max(nums[0], helper(nums[1 : ]), helper(nums[ : -1]))