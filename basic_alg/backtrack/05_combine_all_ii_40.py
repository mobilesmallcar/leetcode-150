# 40. 组合总和 II
# https://leetcode.cn/problems/combination-sum-ii/
from typing import List


class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        result = []
        path = []
        candidates.sort()
        def backtrack(available,current_sum):
            if current_sum == target:
                result.append(path[:])
                return
            for i in range(len(available)):
                value = available[i] + current_sum
                if value > target:
                    break
                if i > 0 and available[i] == available[i - 1]:
                    continue
                path.append(available[i])
                backtrack(available[i+1:],value)
                path.pop()
        backtrack(candidates,0)
        return result

solution = Solution()
print(solution.combinationSum2([10,1,2,7,6,1,5], target = 8))
