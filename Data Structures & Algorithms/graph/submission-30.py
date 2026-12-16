class Graph:
    
    def __init__(self):
        self.adj = {}


    def addEdge(self, src: int, dst: int) -> None:
        if src not in self.adj:
            self.adj[src] = set()
        if dst not in self.adj:
            self.adj[dst] = set()
        
        self.adj[src].add(dst)


    def removeEdge(self, src: int, dst: int) -> bool:
        if src not in self.adj or dst not in self.adj[src]:
            return False
        self.adj[src].remove(dst)
        return True

    def hasPath(self, src: int, dst: int) -> bool:
        visited = set()
        return self.dfs(src, dst,visited)
        #return self.bfs(src, dst)

    def dfs(self, src, dst, visited):
        if src == dst:
            return True

        visited.add(src)
        
        for neighbor in self.adj.get(src, []):
            if neighbor not in visited and self.dfs(neighbor, dst, visited):
                return True
        return False

    def bfs(self, src, dst):
        queue = deque([src])
        visited = set()

        while queue:
            curr = queue.popleft()

            if curr == dst:
                return True

            visited.add(curr)

            for neighbor in self.adj.get(curr, []):
                if curr not in visited and self.bfs(curr, dst):
                    queue.append(curr)
                    visited.add(curr)
        return False

