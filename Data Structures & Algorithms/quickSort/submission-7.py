# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def quickSort(self, pairs: List[Pair]) -> List[Pair]:
        return self.quick_sort_helper(pairs = pairs, start = 0, end = len(pairs) -1)
        #return pairs

    def quick_sort_helper(self, pairs, start, end):
        if (end - start + 1) <= 1:
            return pairs
        
        #pivot = pairs[end]
        left = start

        for i in range(start, end):
            if pairs[i].key < pairs[end].key:
                pairs[left], pairs[i]= pairs[i], pairs[left]
                left += 1
        
        pairs[end], pairs[left] = pairs[left], pairs[end]

        self.quick_sort_helper(pairs, start, left - 1)
        self.quick_sort_helper(pairs, left + 1, end)
        return pairs


        