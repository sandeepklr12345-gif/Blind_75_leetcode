class Solution(object):
    def productExceptSelf(self, nums):
        answer = [0] * len(nums)
        prefix = 1
        for i in range(len(nums)):
            answer[i] = prefix
            prefix = prefix * nums[i]
        sufix = 1
        for j in range(len(nums) - 1, -1, -1):
            answer[j] = answer[j] * sufix
            sufix = sufix * nums[j]
        return answer
        
