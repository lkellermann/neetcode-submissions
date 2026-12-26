# Dynamic Programming Solution
# Time: O(N*M)
# Space: O(N*M)

class Solution:
    def maximumProfit(self, profit: List[int], weight: List[int], capacity: int) -> int:
        N, M = len(profit), capacity
        
        # Initialize grid
        dp = [[0] * (M + 1) for _ in range(N)]

        # Fill the first column and row to reduce edge cases:
        for i in range(N):
            dp[i][0] = 0
        for c in range(1, M + 1):
            if c >= weight[0]:
                dp[0][c] = profit[0]
        for i in range(1, N):
            for c in range(1, M + 1):
                skip = dp[i - 1][c]
                include = 0
                if c - weight[i] >= 0:
                    include = profit[i] + dp[i - 1][c - weight[i]]
                dp[i][c] = max(include, skip)
        return dp[N-1][M]


