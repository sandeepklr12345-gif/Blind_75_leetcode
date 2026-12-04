class Solution(object):
    def lengthOfLongestSubstring(self, s):
        """
        :type s: str
        :rtype: int
        """
        longest = 0
        j=0
        seen = []
        for i in range(len(s)):
            if s[i] not in seen:
                seen.append(s[i])
            else:
                while s[i] in seen:
                    seen.remove(s[j])
                    j+=1
                seen.append(s[i])
            longest = max(longest, len(seen))  
        return longest     

            
        
