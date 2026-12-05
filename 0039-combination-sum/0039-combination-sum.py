class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        res = []
        path = []
        def dfs(i: int, total: int) -> None:
            if total == target:
                res.append(path.copy())
                return
            if total > target or i >= len(candidates):
                return
            path.append(candidates[i])
            dfs(i, total + candidates[i])
            path.pop()
            dfs(i + 1, total)
        dfs(0, 0)
        return res