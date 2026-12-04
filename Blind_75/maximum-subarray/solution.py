class Solution(object):
    def maxSubArray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        max_sum = float('-inf')
        total = 0
        current_sum = 0
        for i in range(len(nums)):
            current_sum += nums[i]
            if current_sum < nums[i]:
                current_sum = nums[i]
            max_sum = max(max_sum, current_sum)
        return max_sum
