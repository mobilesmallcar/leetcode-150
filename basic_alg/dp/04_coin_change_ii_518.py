# 518. 零钱兑换 II
# https://leetcode.cn/problems/coin-change-ii/description/
from typing import List


class Solution:
    def change(self, amount: int, coins: List[int]) -> int:

        dp = [0] * (amount + 1)
        dp[0] = 1

        for coin in coins:
            for j in range(coin, amount + 1):
                dp[j] = dp[j] + dp[j - coin]

        return dp[amount]


s = Solution()
print(s.change(5, [1, 2, 5]))