class Solution:
    def shortestPath(self, n: int, edges: List[List[int]], src: int) -> Dict[int, int]:
        adj = defaultdict(list)
        visited = set()
        heap = [[0, src]] # w, u
        res = {}

        for u, v, w in edges:
            adj[u].append([v, w])
        
        while heap:
            w, u = heapq.heappop(heap)
            if u not in visited:
                for nn, ww in adj[u]:
                    if nn not in visited:
                        heapq.heappush(heap, [ww + w, nn])
                res[u] = w
                visited.add(u)
        
        for i in range(n):
            if i not in visited:
                res[i] = -1
        return res


        

