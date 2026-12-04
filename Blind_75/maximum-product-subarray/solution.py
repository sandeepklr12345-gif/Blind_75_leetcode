class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        res = max(nums)
        cur_min, cur_max = 1, 1
        for num in nums:
            if nums == 0:
                cur_min, cur_max = 1, 1
                continue
            temp = cur_max * num
            cur_max = max(num * cur_max, num * cur_min, num)
            cur_min = min(temp, num * cur_min, num)
            res = max(res, cur_max)
        return res
