# 77. 组合
# https://leetcode.cn/problems/combinations/
from typing import List


class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:

        path = []
        result = []

        # arr = [i for i in range(1,n+1)]
        def backtrack(start):
            if len(path) == k:
                result.append(path[:])
                return
            for i in range(start,n+1):
                path.append(i)
                backtrack(i+1)
                path.pop()

        backtrack(1)
        return result
#
# sol = Solution()
# print(sol.combine(4,2))
print(3%3)
print(1%3)
print(4%3)

print(3//3)
print(1//3)
n = 6
print(n//3 * 3)
print(n//3 * 3+3)