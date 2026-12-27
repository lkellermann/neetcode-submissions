class Solution:
    def topologicalSort(self, n: int, edges: List[List[int]]) -> List[int]:
        adj = defaultdict(list)
        visited = set()
        visiting = set()
        res = []

        for u, v in edges:
            adj[u].append(v)
        
        def dfs(curr):
            if curr in visited:
                return True
            if curr in visiting:
                return False
            
            visiting.add(curr)

            for nn in adj[curr]:
                if not dfs(nn):
                    return False
            
            visiting.remove(curr)
            visited.add(curr)
            res.append(curr)
            return True

        for i in range(n):
            if not dfs(i):
                return []
        res.reverse()
        return res 
            
            
            
        