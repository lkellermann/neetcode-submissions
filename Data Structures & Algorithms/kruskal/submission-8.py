class UnionFind:
    def __init__(self, n):
        self.parent = [i for i in range(n)]
        self.size = [1] * n

    def find(self, u):
        if u != self.parent[u]:
            self.parent[u] = self.find(self.parent[u])
        return self.parent[u]
    
    def union(self, u, v):
        root_u = self.find(u)
        root_v = self.find(v)

        if root_u == root_v:
            return False

        if self.size[root_u] >= self.size[root_v]:
            self.parent[root_v] = root_u
            self.size[root_u] += self.size[root_v]
        else:
            self.parent[root_u] = root_v
            self.size[root_v] += self.size[root_u]
        return True


class Solution:
    def minimumSpanningTree(self, n: int, edges: List[List[int]]) -> int:
        uf = UnionFind(n)
        heap = []
        res = 0 # weigth

        for u, v, w in edges:
            heapq.heappush(heap, [w, u, v])
        
        while heap and n > 1:
            w, u, v = heapq.heappop(heap)

            if uf.union(u, v):
                res += w
                n -= 1
    
        if n == 1:
            return res
        return - 1
                
        
