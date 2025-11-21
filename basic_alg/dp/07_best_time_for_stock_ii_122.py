# 122. 买卖股票的最佳时机 II
# https://leetcode.cn/problems/best-time-to-buy-and-sell-stock-ii/description/
from typing import List


class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if not prices:
            return 0
        n = len(prices)
        dp = [[0] * 2 for _ in range(n)]

        # 初始状态
        dp[0][0] = 0  # 全部持有金额
        dp[0][1] = -prices[0]  # 全部持有股票

        #在上升的时候，持有股票不变，所以利润就能一直取到最大值，
        # 在下降的时候，利润不变，就要买入股票

        # [7, 1, 5, 3, 6, 4]
        # [[0, -7], [0, -1], [4, -1], [4, 1], [7, 1], [7, 3]]
        for i in range(1, n):
            if i ==2:
                a = 1
            dp[i][0] = max(dp[i-1][0],dp[i-1][1]+prices[i])
            dp[i][1] = max(dp[i-1][1],dp[i-1][0]-prices[i])

        return dp[n - 1][0]  # 最后不持有利润最大


sol = Solution()
print(sol.maxProfit([7, 1, 5, 3, 6, 4]))
