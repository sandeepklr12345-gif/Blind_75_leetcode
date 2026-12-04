class Solution(object):
    def isPalindrome(self, s):
        """
        :type s: str
        :rtype: bool
        """
        s = ''.join(ch for ch in s if ch.isalpha() or ch.isdigit()).lower()
        r = s[::-1]
        return s == r
