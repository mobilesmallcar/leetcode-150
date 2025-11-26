#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LeetCode 35: 搜索插入位置
https://leetcode.cn/problems/search_insert_position/

所属模块: 18_binary_search
"""

from typing import List


class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        left, right = 0, len(nums)
        while left < right:
            mid = left + (right - left) // 2
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid
        return left

