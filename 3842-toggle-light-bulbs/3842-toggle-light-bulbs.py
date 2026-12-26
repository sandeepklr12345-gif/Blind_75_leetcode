from collections import Counter
class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        res = []
        bulbs = Counter(bulbs)
        for key, value in bulbs.items():
            if value % 2 != 0:
                res.append(key)
        res.sort()
        return res