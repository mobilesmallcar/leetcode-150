#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LeetCode 33: 搜索旋转排序数组
https://leetcode.cn/problems/search_in_rotated_sorted_array/

所属模块: 18_binary_search
"""

from typing import List


class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left, right = 0, len(nums) - 1
        while left <= right:
            mid = left + (right - left) // 2

            if nums[mid] == target:
                return mid
            # 说明左边有序
            if nums[left] <= nums[mid]:#注意等于
                if nums[left] <= target < nums[mid]:
                    right = mid - 1
                else:
                    left = mid + 1
            else:
                if nums[mid] < target <= nums[right]:
                    left = mid + 1
                else:
                    right = mid - 1
        return -1
