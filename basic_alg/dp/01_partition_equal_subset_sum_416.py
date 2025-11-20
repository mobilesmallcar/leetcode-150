# 416. 分割等和子集
# https://leetcode.cn/problems/partition-equal-subset-sum/description/
from typing import List


class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)
        if total % 2 != 0:
            return False
        # n = len(nums)
        p = total // 2
        dp = [False] * (p+1)
        dp[0] = True
        for num in nums:
            if dp[p]:
                return True
            for j in range(p,num-1,-1):
                if dp[j - num]:
                    dp[j] = True
        return dp[p]

# 用回溯算法实现
# class Solution:
#     def canPartition(self, nums: List[int]) -> bool:
#         total = sum(nums)
#         nums.sort()
#         if total % 2 != 0:
#             return False
#         target = total // 2
#         n = len(nums)
#         def backtrack(current=0, start=0):
#             if current == target:
#                 return True
#             if current > target:
#                 return False
#
#             for i in range(start,n):
#                 temp_value = current + nums[i]
#                 if temp_value > target:
#                     break
#                 if i > start and nums[i] == nums[i-1]:
#                     continue
#                 if backtrack(temp_value, i+1):
#                     return True
#             return False
#
#
#         return backtrack(0,0)

s = Solution()
# print(s.canPartition([1,2,3,8])) #False

assert s.canPartition([1, 5, 11, 5]) == True
assert s.canPartition([1, 2, 3, 5]) == False
assert s.canPartition([4,4,4,4,4,4,4,4,8,8,8,8,8,8,8,8,12,12,12,12,12,12,12,12,16,16,16,16,16,16,16,16,20,20,20,20,20,20,20,20,24,24,24,24,24,24,24,24,28,28,28,28,28,28,28,28,32,32,32,32,32,32,32,32,36,36,36,36,36,36,36,36,40,40,40,40,40,40,40,40,44,44,44,44,44,44,44,44,48,48,48,48,48,48,48,48,52,52,52,52,52,52,52,52,56,56,56,56,56,56,56,56,60,60,60,60,60,60,60,60,64,64,64,64,64,64,64,64,68,68,68,68,68,68,68,68,72,72,72,72,72,72,72,72,76,76,76,76,76,76,76,76,80,80,80,80,80,80,80,80,84,84,84,84,84,84,84,84,88,88,88,88,88,88,88,88,92,92,92,92,92,92,92,92,96,96,96,96,96,96,96,96,97,99]) == False
assert s.canPartition([1,2,3,8]) == False

print("✅ 全部求解正确！")
