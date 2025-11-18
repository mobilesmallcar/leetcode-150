# 46. 全排列
# https://leetcode.cn/problems/permutations/description/
from typing import List

class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        path = []
        result = []

        n = len(nums)
        def backtrack(available):
            if len(path) == n:
                result.append(path[:])
                return

            for i in range(0,len(available)):
                path.append(available[i])

                new_available = available[:i] + available[i+1:]
                backtrack(new_available)

                path.pop()
        backtrack(nums)
        return result

sol = Solution()
nums = [1,2,3]
nums = [1,1,2]
print(sol.permute(nums))