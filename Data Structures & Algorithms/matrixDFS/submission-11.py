class Solution:
    def countPaths(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        if grid[0][0] == 1 or grid[rows - 1][cols - 1] == 1:
            return 0

        def dfs(grid, r, c):
            if min(r, c) < 0 or r >= rows or c >= cols or grid[r][c] == 1:
                return 0
            if (r, c) == (rows - 1, cols - 1):
                return 1
            
            count = 0
            grid[r][c] = 1
            
            count += dfs(grid, r + 1, c)
            count += dfs(grid, r - 1, c)
            count += dfs(grid, r, c + 1)
            count += dfs(grid, r, c - 1)

            grid[r][c] = 0
            return count
        return dfs(grid, 0, 0)