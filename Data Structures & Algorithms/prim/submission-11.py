class Solution:
    def minimumSpanningTree(self, n: int, edges: List[List[int]]) -> int:
        heap = [[0, 0]] # w, node
        res = 0
        visited = set()
        adj = defaultdict(list)

        for u, v, w in edges:
            adj[u].append([v, w])
            adj[v].append([u, w])

        while heap and len(visited) < n:
            w, v = heapq.heappop(heap)
            if v not in visited:
                for vv, ww in adj[v]:
                    if vv not in visited:
                        heapq.heappush(heap, [ww, vv])
                visited.add(v)
                res += w
        if len(visited) == n:
            return res
        return -1