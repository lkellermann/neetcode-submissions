class Solution:
    def maximumProfit(self, profit: List[int], weight: List[int], capacity: int) -> int:
        # capacity = max_capacity or total_capacity
        row = [0] * (capacity + 1) # indexes mean capacity, the value means the max profit.

        for i in range(len(profit)):
            for current_capacity in range(capacity, weight[i] - 1, -1):
                new_capacity = current_capacity - weight[i]
                row[current_capacity] = max(row[current_capacity], profit[i] + row[new_capacity])
        return row[capacity]
            


        
