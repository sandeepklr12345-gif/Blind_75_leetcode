class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        track = [0] * (n + 1)
        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)
                track[left] += 1
                track[right + 1] -= 1
        lit = [False] * n
        active = 0
        for i in range(n):
            active += track[i]
            lit[i] = active > 0
        added = 0
        i = 0
        while i < n:
            if lit[i]:
                i += 1
            else:
                added += 1
                i += 3
        return added