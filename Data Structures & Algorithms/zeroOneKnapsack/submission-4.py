class Solution:
    def maximumProfit(self, profit: List[int], weight: List[int], capacity: int) -> int:
        row = [0] * (capacity + 1)
        for i in range(len(profit)):
            # Right to left: row[c - weight[i]] must still be the row above. Left to right it would
            # already include item i, so the item could be taken twice (the unbounded knapsack).
            for c in range(capacity, weight[i] - 1, -1):
                row[c] = max(profit[i] + row[c - weight[i]], row[c])
        return row[capacity]