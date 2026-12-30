from collections import Counter
class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        seen = Counter(arr)
        count = 0
        for key, value in seen.items():
            if value == 1:
                count += 1
                if count == k:
                    return key
        return ""