# 494. 目标和
# https://leetcode.cn/problems/target-sum/description/
from typing import List


class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        total = sum(nums)
        if abs(target) > total or (total + target) % 2 != 0:
            return 0
        p = (total + target) // 2
        if p < 0:
            return 0

        dp = [0] * (p + 1)
        dp[0] = 1

        for num in nums:
            for j in range(p, num - 1, -1):
                dp[j] = dp[j] + dp[j - num]
        return dp[p]


s = Solution()
print(s.findTargetSumWays(nums=[1, 0], target=1))
