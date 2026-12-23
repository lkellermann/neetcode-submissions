class Solution:
    def minimumSpanningTree(self, n: int, edges: List[List[int]]) -> int:
        adj = {}
        for i in range(n):
            adj[i] = []
        for u, v, w in edges:
            adj[u].append([v, w])
            adj[v].append([u, w])
        
        res = 0
        visited = set()
        heap = [[0 , 0]] # w, v

        while len(visited) < n and heap:
            w, v = heapq.heappop(heap)
            if v in visited:
                continue
            res += w
            visited.add(v)

            for neighbor, weight in adj[v]:
                if neighbor not in visited:
                    heapq.heappush(heap, [weight, neighbor])

        if n == len(visited):
            return res
        return -1