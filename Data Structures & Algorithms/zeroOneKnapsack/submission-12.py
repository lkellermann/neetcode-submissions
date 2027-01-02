class Solution:
    def maximumProfit(self, profit: List[int], weight: List[int], capacity: int) -> int:
        row = [0] * (capacity + 1)
        for item in range(len(profit)):
            for current_capacity in range(capacity, weight[item] - 1, -1):
                new_capacity = current_capacity - weight[item]
                row[current_capacity] = max(row[current_capacity], row[new_capacity] + profit[item])
        return row[capacity]
