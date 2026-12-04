class Solution(object):
    def isValid(self, s):
        stack = []
        pairs = {
            ')': '(',
            ']': '[',
            '}': '{'
        }
        for ch in s:
            if ch == '(' or ch == '[' or ch == '{':
                stack.append(ch)
            else:
                if len(stack) == 0 or stack[-1] != pairs[ch]:
                    return False
                else:
                    stack.pop()
        if len(stack) == 0: return True
        else: return False

