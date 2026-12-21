class Solution:
    def shortestPath(self, n: int, edges: List[List[int]], src: int) -> Dict[int, int]:
        adj = {}
        for i in range(n):
            adj[i] = []
        
        for s, d, weight in edges:
            adj[s].append([d, weight])
        
        result = {} # Maps vertex - > distance of the shortest path
        min_heap = [[0, src]]

        while min_heap:
            w1, n1 = heapq.heappop(min_heap)
            if n1 in result:
                continue
            result[n1] = w1

            # Checking the neighbor
            for n2, w2 in adj[n1]:
                if n2 not in result:
                    heapq.heappush(min_heap, [w1 + w2, n2])
        
        for i in range(n):
            if i not in result:
                result[i] = -1
        
        return result
