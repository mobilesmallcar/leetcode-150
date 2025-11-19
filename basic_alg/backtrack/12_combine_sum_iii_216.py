# 216. 组合总和 III
# https://leetcode.cn/problems/combination-sum-iii/description/
from typing import List


class Solution:
    def combinationSum3(self, k: int, n: int) -> List[List[int]]:
        res = []
        path = []

        nums = [i for i in range(1, 10)]

        def backtrack(current, available):
            if len(path) == k:
                if current == n:
                    res.append(path[:])
                return

            for i in range(len(available)):
                temp_value = available[i] +current

                if current > n:
                    break
                path.append(available[i])

                backtrack(temp_value, available[i + 1:])
                path.pop()

        backtrack(0, nums)
        return res

s = Solution()
print(s.combinationSum3(3,7))
# print(s.combinationSum3([1, 2, 3], 4))