# 47. 全排列 II
# https://leetcode.cn/problems/permutations-ii/description/
from typing import List


class Solution:
    def partition(self, s: str) -> List[List[str]]:
        path = []
        result = []

        n = len(s)

        def backtrack(start):
            if start == n:
                result.append(path[:])
                return

            for end in range(start, n):
                if self.isPalindrome(s, start, end):
                    path.append(s[start:end + 1])
                    backtrack(end + 1)
                    path.pop()

        backtrack(0)
        return result

    def isPalindrome(self, s, i, j):
        if not s:
            return True
        while i < j:
            if s[i] != s[j]:
                return False
            i += 1
            j -= 1
        return True


so = Solution()
res = so.partition("aab")
print(res)
