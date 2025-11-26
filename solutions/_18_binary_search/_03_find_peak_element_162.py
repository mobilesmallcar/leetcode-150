#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LeetCode 162: 寻找峰值
https://leetcode.cn/problems/find_peak_element/

所属模块: 18_binary_search
"""

from typing import List


class Solution:
    def findPeakElement(self, nums: List[int]) -> int:
        left, right = 0, len(nums) - 1
        while left < right:
            mid = (left + right) // 2
            if nums[mid] < nums[mid + 1]:
                # 右边更大，说明峰值在右边
                left = mid + 1
            else:
                # nums[mid] > nums[mid + 1]，峰值在左边（包括 mid）
                right = mid
        return left  # 或 right，此时 left == right



