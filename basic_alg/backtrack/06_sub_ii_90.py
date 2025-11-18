# 90. 子集 II
# https://leetcode.cn/problems/subsets-ii/description/
from typing import List


class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        result = []
        path = []
        nums.sort()

        n = len(nums)

        def backtrack(available):

            result.append(path[:])
            if len(path) == n:
                return

            for i in range(len(available)):
                if i > 0 and available[i] == available[i - 1]:
                    continue
                path.append(available[i])
                backtrack(available[i + 1:])
                path.pop()

        backtrack(nums)
        return result


sol = Solution()
nums = [1, 2, 2]
print(sol.subsetsWithDup(nums))
