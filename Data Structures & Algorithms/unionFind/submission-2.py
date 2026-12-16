class UnionFind:
    
    def __init__(self, n: int):
        
        # index = child value.
        # value at the index = parent value.
        # At the begining, each node point to itself: 1 -> 1
        self.parent = [i for i in range(n)]
        
        # Why do I need the size?
        self.size = [1] * n
        # Why do I need the number of components?
        self.num_components = n

        

    def find(self, x: int) -> int:
        # Find the root of a component x:
        # Base case: the root node is the only node allowed to point
        # to other nodes AND itself.
        
        # If the node is not pointing to itself:
        if x != self.parent[x]:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]
        

    def isSameComponent(self, x: int, y: int) -> bool:
        return self.find(x) == self.find(y)


    def union(self, x: int, y: int) -> bool:
        # Connecting x and y
        root_x = self.find(x)
        root_y = self.find(y)

        if root_x != root_y:
            if self.size[root_x] < self.size[root_y]:
                self.parent[root_x] = root_y
                self.size[root_y] += self.size[root_x]
            else:
                self.parent[root_y] = root_x
                self.size[root_x] += self.size[root_y]
            self.num_components -= 1
            return True
        return False
        

    def getNumComponents(self) -> int:
        return self.num_components

