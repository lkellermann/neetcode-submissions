class Solution:
    def minimumSpanningTree(self, n: int, edges: List[List[int]]) -> int:
        adj = {}
        
        for i in range(n):
            adj[i] = []
        for u, v, w in edges:
            adj[u].append([v, w])
            adj[v].append([u, w])
        
        heap = [[0, 0]] # w, v
        visited = set()
        res = 0

        while heap and len(visited) < n:
            w, v = heapq.heappop(heap)
            if v in visited:
                continue
            res += w
            visited.add(v)

            for nb, wnb in adj[v]:
                if nb not in visited:
                    heapq.heappush(heap, [wnb, nb])
        
        if len(visited) == n:
            return res
        return -1 