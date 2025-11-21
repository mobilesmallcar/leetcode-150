# 121. 买卖股票的最佳时机
# https://leetcode.cn/problems/best-time-to-buy-and-sell-stock/description/
from typing import List


class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # if not prices:
        #     return 0
        # n = len(prices)
        # dp = [[0] * 2 for _ in range(n)]
        #
        # dp[0][0] = 0
        # dp[0][1] = -prices[0]
        #
        # for i in range(1,n):
        #     dp[i][0] = max(dp[i-1][0],dp[i-1][1]+prices[i])
        #     dp[i][1] = max(dp[i-1][1],-prices[i])
        # return dp[n-1][0]

        if not prices:
            return 0

        #利润
        sold = 0
        #持有的股票
        held = -prices[0]

        for i in range(1,len(prices)):
            sold = max(sold,prices[i]+ held)
            held = max(held,-prices[i])

        return sold
sol = Solution()
print(sol.maxProfit([7, 1, 5, 3, 6, 4]))
