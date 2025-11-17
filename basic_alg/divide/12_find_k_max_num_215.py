import random
from typing import List


# class Solution:
#     def findKthLargest(self, nums: List[int], k: int) -> int:
#         return self.quick_sort(nums, 0, len(nums) - 1, k - 1)
#
#     def quick_sort(self, arr, low, high, k):
#         if low == high:
#             return arr[low]
#         pivot_random = random.randint(low, high)
#         arr[pivot_random], arr[high] = arr[high], arr[pivot_random]
#
#         pivot_index = self.partation(arr, low, high)
#
#         if pivot_index == k:
#             return arr[pivot_index]
#         elif pivot_index < k:
#             return self.quick_sort(arr, pivot_index + 1, high, k)
#         else:
#             return self.quick_sort(arr, low, pivot_index - 1, k)
#
#     def partation(self, arr, low, high):
#         pivot = arr[high]
#         i = low
#         for j in range(low, high):
#             if arr[j] > pivot:
#                 arr[i], arr[j] = arr[j], arr[i]
#                 i += 1
#         arr[i], arr[high] = arr[high], arr[i]
#         return i

class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        k = k - 1  # 转为索引（第1大 → 索引0）
        low, high = 0, len(nums) - 1

        while low <= high:
            # 随机选 pivot
            pivot_idx = random.randint(low, high)
            nums[pivot_idx], nums[high] = nums[high], nums[pivot_idx]
            pivot = nums[high]

            # 三路划分：[low, lt) > pivot, [lt, gt] == pivot, (gt, high] < pivot
            lt = low  # > pivot 的右边界
            gt = high - 1  # < pivot 的左边界
            i = low  # 当前指针

            while i <= gt:
                if nums[i] > pivot:
                    nums[i], nums[lt] = nums[lt], nums[i]
                    lt += 1
                    i += 1
                elif nums[i] < pivot:
                    nums[i], nums[gt] = nums[gt], nums[i]
                    gt -= 1
                    # 注意：i 不增加，因为交换来的 nums[gt] 未检查
                else:  # nums[i] == pivot
                    i += 1

            # 把 pivot 放到中间（与 gt+1 交换）
            nums[gt + 1], nums[high] = nums[high], nums[gt + 1]

            # 现在：[low, lt-1] > pivot, [lt, gt+1] == pivot, [gt+2, high] < pivot
            if k < lt:
                # 第 k 大在 > pivot 区域
                high = lt - 1
            elif k > gt + 1:
                # 第 k 大在 < pivot 区域
                low = gt + 2
            else:
                # k 落在 == pivot 区域，直接返回
                return pivot

        return nums[low]  # 理论上不会走到这里

sol = Solution()
print(sol.findKthLargest([3,2,1,5,6,4], k = 3))