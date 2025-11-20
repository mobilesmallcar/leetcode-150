# 494. 目标和
# https://leetcode.cn/problems/target-sum/
from typing import List


class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        # total = sum(nums)
        # if abs(target) > total or (target + total) % 2 != 0:
        #     return 0
        # p = (total + target) // 2
        # dp = [0] * (p + 1)
        # dp[0] = 1
        #
        # for num in nums:
        #     for j in range(p, num - 1, -1):
        #         dp[j] += dp[j - num]
        #
        # return dp[p]
        if target < 0:
            return 0
        dp = [0] * (target + 1)
        dp[0] = 1  # 和为0的子集：空集，1种

        for num in nums:
            # 注意：必须倒序！防止重复使用 num
            for j in range(target, num - 1, -1):
                dp[j] += dp[j - num]

        return dp[target]

s = Solution()
# print(s.findTargetSumWays([1, 1, 1, 1, 1], 1))
# print(s.findTargetSumWays([1, 0], 1))
print(s.findTargetSumWays([0,1,1,1], 2))
