class Solution:
    def secondHighest(self, s: str) -> int:
        s_max = ans = -1
        for ch in s:
            if ch.isdigit():
                num = int(ch)
                if num > ans:
                    s_max = ans
                    ans = num
                elif ans > num and num > s_max:
                    s_max = num
        return s_max