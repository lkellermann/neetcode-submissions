# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def quickSort(self, pairs: List[Pair]) -> List[Pair]:
        def helper(pairs, start, end):
            if (end - start + 1) <= 1:
                return pairs
            
            left = start

            for i in range(start, end):
                if pairs[i].key < pairs[end].key:
                    pairs[i], pairs[left] = pairs[left], pairs[i]
                    left += 1

            pairs[left], pairs[end] = pairs[end], pairs[left]

            helper(pairs, start, left - 1)
            helper(pairs, left + 1, end)
            return pairs

        return helper(pairs = pairs, start = 0, end = len(pairs) - 1)
    
        