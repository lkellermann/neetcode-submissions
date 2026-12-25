class Solution:
    def minimumSpanningTree(self, n: int, edges: List[List[int]]) -> int:
        adj = defaultdict(list)
        res = 0
        heap = [[0, 0]] # w, node
        visited = set()

        for u, v, w in edges:
            adj[u].append([v,w])
            adj[v].append([u,w])

        while heap and len(visited) < n :
            w, u = heapq.heappop(heap)
            if u not in visited:
                #visited.add(u)
                res += w
                for unb, wnb in adj[u]:
                    if unb not in visited:
                        heapq.heappush(heap, [wnb, unb])
                visited.add(u)
        if len(visited) == n:
            return res
        return -1