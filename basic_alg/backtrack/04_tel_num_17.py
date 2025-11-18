# 17. 电话号码的字母组合
# https://leetcode.cn/problems/subsets/description/
from typing import List

class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        phoneMap = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz",
        }
        result = []
        path = []
        n = len(digits)
        def backtrack(available):
            if len(path) == n:
                result.append(''.join(path))
                return
            for i in range(len(available)):
                zm = phoneMap[available[i]]
                for j in range(len(zm)):
                    path.append(zm[j])
                    backtrack(available[i+1:])
                    path.pop()
        backtrack(digits)
        return result

sol = Solution()
print(sol.letterCombinations("23"))