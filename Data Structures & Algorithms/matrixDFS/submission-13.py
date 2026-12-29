class Solution:
    def countPaths(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        
        def dfs(grid, r, c):
            if min(r, c) < 0 or r >= rows or c >= cols or grid[r][c] == 1:
                return 0
            if (r, c) == (rows - 1, cols - 1):
                return 1
            
            grid[r][c] = 1
            paths = 0
            
            paths += dfs(grid, r + 1, c)
            paths += dfs(grid, r - 1, c)
            paths += dfs(grid, r, c + 1)
            paths += dfs(grid, r, c - 1)

            grid[r][c] = 0

            return paths
            
        return dfs(grid, 0, 0)

