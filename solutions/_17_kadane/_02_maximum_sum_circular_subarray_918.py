#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LeetCode 918: 环形子数组的最大和
https://leetcode.cn/problems/maximum_sum_circular_subarray/

所属模块: 17_kadane
"""

from typing import List


class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        max_val = float("-inf")
        min_val = float('inf')
        current = current_min = 0
        total = 0
        for num in nums:
            current = max(num, current + num)
            max_val = max(max_val, current)

            current_min = min(num, current_min + num)
            min_val = min(min_val, current_min)
            total += num

        if max_val < 0:
            return max_val
        return max(total - min_val, max_val)
