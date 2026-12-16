class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n
        dp0 = 1
        dp1 = 1
        dp0_prev = 0
        ans = 1
        for i in range(1, n):
            if dp0 + 1 > ans:
                ans = dp0 + 1
            new_dp0 = dp0 + 1 if nums[i] >= nums[i - 1] else 1
            new_dp1 = 2
            if nums[i] >= nums[i - 1] and dp1 + 1 > new_dp1:
                new_dp1 = dp1 + 1
            if i >= 2 and nums[i] >= nums[i - 2] and dp0_prev + 2 > new_dp1:
                new_dp1 = dp0_prev + 2
            if new_dp1 > ans:
                ans = new_dp1
            dp0_prev = dp0
            dp0 = new_dp0
            dp1 = new_dp1
        return ans