class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        res = []
        n,m = len(land), len(land[0])
        for i in range(n):
            for j in range(m):
                if land[i][j] == 1:
                    if (i > 0 and land[i - 1][j] == 1) or (j > 0 and land[i][j - 1] == 1):
                        continue
                    r2, c2 = i, j 
                    while r2 + 1 < n and land[r2 + 1][j] == 1:
                        r2 += 1
                    while c2 + 1 < m and land[i][c2 + 1] == 1:
                        c2 += 1
                    res.append([i, j, r2, c2])
        return res