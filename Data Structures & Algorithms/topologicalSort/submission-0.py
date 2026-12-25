class Solution:
    def topologicalSort(self, n: int, edges: List[List[int]]) -> List[int]:
        adj = defaultdict(list)

        for u, v in edges:
            adj[u].append(v)

        visited = set()  # visited nodes
        visiting = set() # nodes being visited in the current dfs call (goal: detect cycles)
        res = []
        

        def dfs(curr):
            if curr in visited:
                return True
            if curr in visiting:
                return False

            visiting.add(curr)
            for neighbor in adj[curr]:
                if not dfs(neighbor):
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