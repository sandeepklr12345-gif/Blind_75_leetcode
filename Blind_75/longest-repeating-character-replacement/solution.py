class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        j = 0
        count = {}
        max_freq = 0
        max_len = 0
        for i in range(len(s)):
            count[s[i]] = count.get(s[i], 0) + 1
            max_freq = max(max_freq, count[s[i]])
            while (i - j + 1) - max_freq > k:
                count[s[j]] -= 1
                j += 1
            max_len = max(max_len, i - j + 1)
        return max_len
