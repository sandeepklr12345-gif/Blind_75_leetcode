class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        j = 0
        k = 0
        for i in range(len(s)):
            ch = s[j:i + 1]
            if k < len(words) and ch == words[k]:
                k += 1 
                j = i + 1
        return j == len(s)