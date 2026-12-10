class Solution:
    def hIndex(self, citations: list[int]) -> int:
        n = len(citations)
        ans = 0
        citations.sort(reverse = True)
        for i in range(n):
            if citations[i] >= (i + 1):
                ans = i + 1
        return ans