# 491. 非递减子序列
# https://leetcode.cn/problems/non-decreasing-subsequences/description/
from typing import List


class Solution:
    def findSubsequences(self, nums: List[int]) -> List[List[int]]:
        res = []
        path = []
        n = len(nums)

        def backtrack(start):
            if len(path) >= 2:
                res.append(path[:])
            if start == n:
                return
            used = set()
            for i in range(start, n):
                if nums[i] in used:
                    continue
                if path and path[-1] > nums[i]:
                    continue
                used.add(nums[i])
                path.append(nums[i])
                backtrack(i + 1)

                path.pop()

        backtrack(0)
        return res


s = Solution()
print(s.findSubsequences([4, 4, 3, 2, 1]))
