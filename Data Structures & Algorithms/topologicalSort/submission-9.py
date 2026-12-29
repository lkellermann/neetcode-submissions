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

            for v in adj[curr]:
                if not dfs(v):
                    return False
            
            res.append(curr)
            visited.add(curr)
            visiting.remove(curr)
            return True
        
        for i in range(n):
            if dfs(i) == False:
                return []
        res.reverse()
        return res

