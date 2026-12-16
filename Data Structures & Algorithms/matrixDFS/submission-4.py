class Solution:
    def countPaths(self, grid: List[List[int]]) -> int:
        ROWS, COLUMNS = len(grid), len(grid[0])

        def dfs(grid: list, r: int, c: int):
            if(
                min(r, c) < 0 or          # out of bound (left or above boundaries)
                r == ROWS or c == COLUMNS or # out of bound (right or below boundaries)
              #  (r, c) in visited or # coordinate points visited already.
                grid[r][c] == 1 # path is blocked
            ):
                return 0

            if (r, c) == (ROWS - 1, COLUMNS -1):
                return 1

            grid[r][c] = 1

            count = 0

            count += dfs(grid, r + 1, c)
            count += dfs(grid, r - 1, c)
            count += dfs(grid, r, c + 1)
            count += dfs(grid, r, c - 1)
            
            grid[r][c] = 0
            return count
        return dfs(grid, 0, 0)
            