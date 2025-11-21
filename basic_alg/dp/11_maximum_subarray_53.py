# 53. 最大子数组和
# https://leetcode.cn/problems/maximum-subarray/description/
from typing import List


class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        max_sum = float('-inf')
        current = 0
        for num in nums:
            current = max(current + num, num)
            max_sum = max(max_sum, current)
        return max_sum


s = Solution()
assert s.maxSubArray([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6
print("✅ 全部求解正确！")
