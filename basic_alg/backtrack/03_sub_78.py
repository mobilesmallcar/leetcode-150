# 78. 子集
# https://leetcode.cn/problems/subsets/description/
from typing import List


class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        path = []
        result = []

        n = len(nums)
        def backtrack(available):
            result.append(path[:])
            if len(path) == n:
                return
            for i in range(len(available)):
                path.append(available[i])
                backtrack(available[i+1:])
                path.pop()
        backtrack(nums)
        return result

sol = Solution()
print(sol.subsets([1,2,3]))