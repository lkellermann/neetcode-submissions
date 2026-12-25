class Solution:
    def shortestPath(self, n: int, edges: List[List[int]], src: int) -> Dict[int, int]:
        adj = defaultdict(list)
        res = {}
        heap = [[0, src]]
        visited = set()

        for u, v, w in edges:
            adj[u].append([v, w])
        
        while heap:
            for _ in heap:
                w, v = heapq.heappop(heap)
                if v not in visited:
                    for nv, nw in adj[v]:
                        if nv not in visited:
                            heapq.heappush(heap, [w + nw, nv])
                    res[v] = w
                    visited.add(v)
        for i in range(n):
            if i not in res:
                res[i] = -1
        return res    
