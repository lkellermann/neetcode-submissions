class Solution:
    def rob(self, nums: List[int]) -> int:
        # edge case: there is only one house
        if len(nums) == 1:
            return nums[0]

        def helper(nums):
            one_before, two_before = 0, 0
            for num in nums:
                curr_max = max(two_before + num, one_before)
                two_before = one_before
                one_before = curr_max
            return one_before
        
        without_first, without_last = helper(nums[1:]), helper(nums[:-1])
        return max(without_first, without_last)