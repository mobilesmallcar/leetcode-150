# 123. 买卖股票的最佳时机 III
# https://leetcode.cn/problems/best-time-to-buy-and-sell-stock-iii/description/
from typing import List


class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # 初始化四个状态
        buy1 = -prices[0]
        sell1 = 0
        buy2 = -prices[0]
        sell2 = 0

        for i in range(1, len(prices)):
            price = prices[i]

            buy1 = max(buy1, -price)
            sell1 = max(sell1, buy1 + price)
            buy2 = max(buy2, sell1 - price)
            sell2 = max(sell2, buy2 + price)

        return sell2

sol = Solution()
# print(sol.maxProfit(prices = [3,3,5,0,0,3,1,4]))#6
# print(sol.maxProfit(prices = [3,4,10,2,0,1,4,5,0,7]))#6
print(sol.maxProfit(prices = [3,4,2,0,1,4,5,0,7]))#6
# print(sol.maxProfit(prices = [1,2,3,4,5]))#4

