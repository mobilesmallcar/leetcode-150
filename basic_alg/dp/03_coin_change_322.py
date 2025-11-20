# 322. 零钱兑换
# https://leetcode.cn/problems/coin-change/description/
from typing import List


class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        p = amount
        dp = [float('inf')] * (p + 1)
        dp[0] = 0

        for num in coins:
            for j in range(num, p + 1):
                dp[j] = min(dp[j], dp[j - num] + 1)

        return dp[p] if dp[p] != float('inf') else -1

sol = Solution()
print(sol.coinChange([1, 2, 5], 11))