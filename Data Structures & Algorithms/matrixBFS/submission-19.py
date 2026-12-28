class Solution:
    def shortestPath(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])

        queue = deque([(0, 0)])

        length = 0

        if grid[0][0] == 1 or grid[rows - 1][cols - 1] == 1:
            return -1

        while queue:
            for _ in range(len(queue)):
                r, c = queue.popleft()

                if (r, c) == (rows - 1, cols - 1):
                    return length
                
                directions = [
                    [1, 0],
                    [-1, 0],
                    [0, -1],
                    [0, 1]
                ]

                for dr, dc in directions:
                    nr, nc = r + dr, c + dc
                    
                    if not ( 
                        min(nr, nc) < 0 or nr >= rows or nc >= cols 
                        or grid[nr][nc] == 1
                    ):
                        queue.append((nr, nc))
                        grid[nr][nc] = 1
            length += 1
        return -1