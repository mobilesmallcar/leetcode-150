from typing import List


class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        def helper(left, right):
            if left == right:
                return nums[left]

            mid = (left + right) // 2

            left_major = helper(left, mid)
            right_major = helper(mid + 1, right)

            if left_major == right_major:
                return left_major

            left_count = sum(1 for i in range(left, right + 1) if nums[i] == left_major)
            right_count = sum(1 for i in range(left, right + 1) if nums[i] == right_major)

            return left_major if left_count > right_count else right_major

        return helper(0, len(nums) - 1)


sol = Solution()
print(sol.majorityElement([8, 9, 8, 9, 8]))
# print(sol.majorityElement([3,2,3]))

