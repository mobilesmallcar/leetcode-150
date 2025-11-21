# 213. 打家劫舍 II
# https://leetcode.cn/problems/house-robber-ii/description/
from typing import List


class Solution:
    def rob(self, nums: List[int]) -> int:
        if not nums:
            return 0
        def rob1(nums):
            prev, prev_prev = 0,0
            for num in nums:
                prev_prev,prev = prev,max(prev,prev_prev+num)
            return prev
        return max(rob1(nums[:-1]), rob1(nums[1:]))


s = Solution()
print(s.rob([2,3,2]))
print(s.rob([1,2,3,1]))
print(s.rob([1, 2, 1, 1]))
