# 70. 爬楼梯
# https://leetcode.cn/problems/climbing-stairs/description/
from typing import List


class Solution:
    def climbStairs(self, n: int) -> int:

        # def helper(k,current,last_val):
        #     if k == 0:
        #         return last_val
        #     return helper(k-1,last_val,current+last_val)
        # return helper(n,0,1)
        if n <= 1:
            return 1
        dp = [0] * (n + 1)
        dp[0] = 1
        dp[1] = 1
        for i in range(2, n + 1):
            dp[i] = dp[i - 1] + dp[i - 2]
        return dp[n]


s = Solution()
print(s.climbStairs(4))
