class Solution:
    def minimumSpanningTree(self, n: int, edges: List[List[int]]) -> int:
        heap = [[0, 0]] # w, u
        adj = defaultdict(list)
        res = 0
        visited = set()

        for u, v, w in edges:
            adj[u].append([v, w])
            adj[v].append([u, w])
        
        while heap and len(visited) < n:
            w, u = heapq.heappop(heap)

            if u not in visited:
                for vv, ww in adj[u]:
                    if vv not in visited:
                        heapq.heappush(heap, [ww, vv])
                res += w
                visited.add(u)
        
        if len(visited) == n:
            return res
        return -1