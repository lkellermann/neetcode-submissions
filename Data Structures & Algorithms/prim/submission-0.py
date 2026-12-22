class Solution:
    def minimumSpanningTree(self, n: int, edges: List[List[int]]) -> int:
        adj = {}
        for i in range(n):
            adj[i] = []
        
        for u, v, w in edges:
            adj[u].append([v, w])
            adj[v].append([u, w])
        
        heap = [[0, 0]] # weight, vertex
        res = 0
        visited = set()

        while len(visited) < n and heap:
            w, v = heapq.heappop(heap)
            if v in visited:
                continue
            visited.add(v)
            
            res += w

            for neighbor, weigth in adj[v]:
                if neighbor not in visited:
                    heapq.heappush(heap, [weigth, neighbor])
            
        if len(visited) == n:
            return res
        return -1