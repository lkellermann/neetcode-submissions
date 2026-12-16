# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def mergeSort(self, pairs: List[Pair]) -> List[Pair]:
        return self.merge_sort_helper(pairs, start = 0, end = len(pairs) - 1)

    def merge_sort_helper(self, pairs, start, end):
        if (end - start + 1) <= 1:
            return pairs

        mid = (start + end) // 2

        # merge left:
        self.merge_sort_helper(pairs, start, mid)
        
        # merge right
        self.merge_sort_helper(pairs, mid + 1, end)

        self.merge_halves(pairs, start, mid, end)

        return pairs

    def merge_halves(self, pairs, start, mid, end):
        left = pairs[start : mid + 1]
        right = pairs[mid + 1 : end + 1]

        l = 0
        r = 0
        p = start

        # merge sorted halves
        while l < len(left) and r < len(right):
            if left[l].key <= right[r].key:
                pairs[p] = left[l]
                p += 1
                l += 1
            else:
                pairs[p] = right[r]
                p += 1
                r += 1
                

        # Merge remaining values of a half
        while l < len(left):
            pairs[p] = left[l]
            l += 1
            p += 1
        
        while r < len(right):
            pairs[p] = right[r]
            r += 1
            p += 1

