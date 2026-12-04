class Solution(object):
    def numIslands(self, grid):
        count = 0
        n = len(grid)
        m = len(grid[0])
        def ShrinkIsland(i,j):
            if i < 0 or i >= n or j < 0 or j >= m:
                return
            if grid[i][j] != '1':
                return
            grid[i][j] = '0' 
            ShrinkIsland(i - 1, j)
            ShrinkIsland(i + 1, j)
            ShrinkIsland(i, j - 1)
            ShrinkIsland(i, j + 1)
        for i in range(n):
            for j in range(m):
                if grid[i][j] == '0':
                    continue
                ShrinkIsland(i,j)
                count += 1
        return count
