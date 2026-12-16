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
        return self.bfs(src, dst)

    def bfs(self, src, dst):
        queue = deque([src])
        visited = set()

        while queue:
            curr = queue.popleft()
            if curr == dst:
                return True
            #queue.append(curr)
    
            for neighbor in self.adj.get(curr, []):
                if neighbor not in visited:
                    queue.append(neighbor)
                    visited.add(neighbor)
        return False

