class Solution:
    def shortestPath(self, grid: List[List[int]]) -> int:
        ROWS, COLUMNS = len(grid), len(grid[0])
        
        if grid[0][0] == 1 or grid[ROWS -1][COLUMNS-1] == 1:
            return -1
        
        queue = deque([(0, 0)])
        length = 0

        while queue:
            for _ in range(len(queue)):
                r, c = queue.popleft()

                if (r, c) == (ROWS -1, COLUMNS -1):
                    return length
                
                directions = [
                    [1, 0],
                    [-1, 0],
                    [0, -1],
                    [0, 1]
                ]

                for dr, dc in directions:
                    nr, nc = r + dr, c + dc
                    if min(nr, nc) < 0 or nr >= ROWS or nc >= COLUMNS or grid[nr][nc] == 1:
                        continue
                    queue.append((nr, nc))
                    grid[nr][nc] = 1
            length += 1
        return -1