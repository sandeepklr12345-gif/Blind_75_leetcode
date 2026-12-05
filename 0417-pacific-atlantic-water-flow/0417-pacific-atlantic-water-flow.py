class Solution:
    def pacificAtlantic(self, heights: list[list[int]]) -> list[list[int]]:
        rows, cols = len(heights), len(heights[0])
        pacific, atlantic = set(), set()
        def dfs(r: int, c: int, visited: set, prev_height: int) -> None:
            if(
                r < 0 or r >= rows or
                c < 0 or c >= cols or
                (r, c) in visited or
                heights[r][c] < prev_height
            ): return
            visited.add((r,c))
            curr_height = heights[r][c]
            dfs(r + 1, c, visited, curr_height)
            dfs(r - 1, c, visited, curr_height)
            dfs(r, c + 1, visited, curr_height)
            dfs(r, c - 1, visited, curr_height)
        for c in range(cols):
            dfs(0, c, pacific, heights[0][c])
            dfs(rows - 1, c, atlantic, heights[rows - 1][c])
        for r in range(rows):
            dfs(r, 0, pacific, heights[r][0])
            dfs(r, cols - 1, atlantic, heights[r][cols - 1])
        return [[r,c] for r,c in (pacific & atlantic)]