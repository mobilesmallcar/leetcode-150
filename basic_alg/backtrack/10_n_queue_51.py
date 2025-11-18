# 51. N 皇后
# https://leetcode.cn/problems/n-queens/description/
from typing import List


class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        def canQueue(path, index):
            if not path:
                return True
            lenth = len(path)
            for i in range(lenth):
                if (path[i] == index or
                        (path[i] + (lenth - i)) == index or
                        (path[i] - (lenth - i)) == index):
                    return False
            return True

        result = []
        path = []

        def backtrack():
            if len(path) == n:
                result.append(path[:])
                return
            for i in range(n):
                if canQueue(path, i):
                    path.append(i)
                    backtrack()
                    path.pop()

        backtrack()
        return [[("." * (index - 0) + "Q" + "." * (n - index - 1)) for index in solution] for solution in result]

sol = Solution()
print(sol.solveNQueens(4))