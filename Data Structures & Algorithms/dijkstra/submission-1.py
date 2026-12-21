class Solution:
    def shortestPath(self, n: int, edges: List[List[int]], src: int) -> Dict[int, int]:
        ## Initialize structure
        adj = {}

        for i in range(n):
            adj[i] = []

        for u, v, w in edges:
            adj[u].append([v, w])
        
        res = {}
        heap = [[0, src]]

        while heap:
            w1, n1 = heapq.heappop(heap)
            if n1 in res:
                continue
            res[n1] = w1

            for nn, ww in adj[n1]:
                if nn not in res:
                    heapq.heappush(heap, [ww + w1, nn])
        
        for i in range(n):
            if i not in res:
                res[i] = -1
        return res



