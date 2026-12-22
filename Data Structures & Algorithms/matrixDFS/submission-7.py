class Solution:
    def countPaths(self, grid: List[List[int]]) -> int:
        rows, columns = len(grid), len(grid[0])

        def dfs(grid, r, c):
            if min(r, c) < 0 or r >= rows or c >= columns or grid[r][c] == 1:
                return 0
            if (r, c) == (rows -1, columns -1):
                return 1
            
            count = 0
            grid[r][c] = 1

            count += dfs(grid, r +1, c)
            count += dfs(grid, r -1, c)
            count += dfs(grid, r, c + 1)
            count += dfs(grid, r, c - 1)

            grid[r][c] = 0

            return count
        return dfs(grid, 0, 0)

            

        