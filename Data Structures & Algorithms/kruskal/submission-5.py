class UnionFind:
    def __init__(self, n):
        self.parent = [x for x in range(n)]
        self.size = [0] * n
    
    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x, y):
        root_x = self.find(x)
        root_y = self.find(y)

        if root_x == root_y:
            return False
        
        if self.size[root_x] > self.size[root_y]:
            self.parent[root_y] = root_x
            self.size[root_x] += self.size[root_y]
        else:
            self.parent[root_x] = root_y
            self.size[root_y] += self.size[root_x]
        return True


class Solution:
    def minimumSpanningTree(self, n: int, edges: List[List[int]]) -> int:
        heap = []
        uf = UnionFind(n)
        res = 0

        for u, v, w in edges:
            heapq.heappush(heap, [w, v, u])

        while heap and n > 1:
            w, v, u = heapq.heappop(heap)
            if uf.union(u, v):
                res += w
                n -= 1
        if n == 1:
            return res      
        return -1