from collections import deque
class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        row, col = len(grid), len(grid[0])
        new = deque([(r,c) for r in range(row) for c in range(col) if grid[r][c] == 2])
        fresh = 0
        for r in range(row):
            for c in range(col):
                if grid[r][c] == 1:
                    fresh += 1
        days = 0
        l = len(new)
        while new and fresh > 0:
            for i in range(l):
                (a, b) = new.popleft()
                if a - 1 >= 0 and grid[a - 1][b] == 1:
                    grid[a - 1][b] = 2
                    new.append((a - 1, b))
                if a + 1 < row and grid[a + 1][b] == 1:
                    grid[a + 1][b] = 2
                    new.append((a + 1, b))
                if b - 1 >= 0 and grid[a][b - 1] == 1:
                    grid[a][b - 1] = 2
                    new.append((a, b - 1))
                if b + 1 < col and grid[a][b + 1] == 1:
                    grid[a][b + 1] = 2
                    new.append((a, b + 1))
            l = len(new)
            fresh -= l
            days += 1
        if fresh:
            return -1
        else: return days 
                