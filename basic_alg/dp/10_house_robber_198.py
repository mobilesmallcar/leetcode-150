# 198. 打家劫舍
# https://leetcode.cn/problems/house-robber/description/
from typing import List


class Solution:
    def rob(self, nums: List[int]) -> int:
        # if not nums:  # ← 新增：安全判断
        #     return 0
        # if len(nums) < 1:
        #     return nums[0]
        #
        # dp = [0] * (len(nums)+1)
        # dp[0] = 0
        # dp[1] = nums[0]
        #
        # for i in range(2,len(nums)+1):
        #     dp[i] = max(dp[i-1],dp[i-2]+nums[i-1])
        #
        # return dp[-1]

        prev = prev_prev = 0
        for num in nums:
            prev_prev, prev = prev, max(prev_prev + num, prev)
        return prev


s = Solution()
print(s.rob([1, 2, 3, 1]))
print(s.rob([2, 7, 9, 3, 1]))
