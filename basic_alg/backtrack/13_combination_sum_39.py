# 39. 组合总和
# https://leetcode.cn/problems/combination-sum/description/
from typing import List


class Solution:
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []
        path = []

        n = len(candidates)
        candidates.sort()

        def backtrack(available, current):
            if current == target:
                res.append(path[:])
                return

            for i in range(len(available)):
                temp_value = current + available[i]
                if temp_value > target:
                    break
                path.append(available[i])

                backtrack(available[i:], temp_value)

                path.pop()

        backtrack(candidates, 0)
        return res

s = Solution()
print(s.combinationSum(candidates = [2,3,6,7], target = 7))#[[2,2,3],[7]]