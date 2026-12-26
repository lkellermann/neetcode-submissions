# Memory optimized DP solution
# Time: O(N*M), Space: O(M)

class Solution:
    def maximumProfit(self, profit: List[int], weight: List[int], capacity: int) -> int:
        N, M = len(profit), capacity
        dp = [0] * (M + 1)

        # Fill the first row to reduce edge cases:
        for c in range(M + 1):
            if weight[0] <= c:
                dp[c] = profit[0]
        for i in range(1, N):
            curr_row = [0] * (M + 1)
            for c in range(1, M + 1):
                skip = dp[c]
                include = 0
                if c - weight[i] >= 0:
                    include = profit[i] + dp[c - weight[i]]
                curr_row[c] = max(include, skip)
            dp = curr_row
        return dp[M]
