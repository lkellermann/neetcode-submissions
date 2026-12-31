class Solution:
    def maximumProfit(self, profit: List[int], weight: List[int], capacity: int) -> int:
        row = [0] * (capacity + 1)

        for i in range(len(profit)):
            for c in range(capacity, weight[i] - 1, -1):
                nc = c - weight[i]
                row[c] = max(row[c], profit[i] + row[nc] )
        return row[capacity]
        
# for c in range(capacity, -1, -1):
#    if c >= weight[i]:
#        row[c] = max(profit[i] + row[c - weight[i]], row[c])