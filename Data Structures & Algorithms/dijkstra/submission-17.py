class Solution:
    def shortestPath(self, n: int, edges: List[List[int]], src: int) -> Dict[int, int]:
        adj = {}

        for i in range(n):
            adj[i] = []
        for u, v, w in edges:
            adj[u].append([v, w])
            #adj[v].append([u, w])

        heap = [[0, src]]
        visited = set()
        res = {}

        while heap:
            for _ in heap:
                w, v = heapq.heappop(heap)

                if v in res:
                    continue
                res[v] = w

                for neighbor, weight in adj[v]:
                    if neighbor not in res:
                        heapq.heappush(heap, [weight + w, neighbor])
        for i in range(n):
            if i not in res:
                res[i] = -1
        return res
                
