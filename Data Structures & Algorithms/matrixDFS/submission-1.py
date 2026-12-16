class Solution:
    def countPaths(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])

        def dfs(grid: list, r: int, c: int, visited: set):
            if (
                min(r, c) < 0 or
                r == ROWS or c == COLS or
                (r, c) in visited or
                grid[r][c] == 1  
            ):
                return 0

            if (r, c) == (ROWS - 1, COLS -1):
                return 1

            visited.add((r, c))

            count = 0

            count += dfs(grid, r + 1, c, visited)
            count += dfs(grid, r - 1, c, visited)
            count += dfs(grid, r, c + 1, visited)
            count += dfs(grid, r, c - 1, visited)

            visited.remove((r, c))
            return count
        return dfs(grid, 0, 0, set())
