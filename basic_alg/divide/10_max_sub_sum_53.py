from typing import List

from typing import List


class Solution:
    def maxSubArray(self, nums: List[int]) -> int:

        n = len(nums)

        def helper(left, right):
            if left == right:
                return nums[left]

            mid = (left + right) // 2
            left_max = helper(left, mid)
            right_max = helper(mid + 1, right)

            left_sum = float('-inf')
            current = 0
            for i in range(mid, -1, -1):
                current += nums[i]
                left_sum = max(left_sum, current)

            right_sum = float('-inf')
            current = 0
            for j in range(mid + 1, right + 1):
                current += nums[j]
                right_sum = max(right_sum, current)

            return max(left_max, right_max, left_sum + right_sum)

        return helper(0, n - 1)


so = Solution()
print(so.maxSubArray(nums=[-1]))
print(so.maxSubArray(nums=[-2, 1, -3, 4, -1, 2, 1, -5, 4]))
