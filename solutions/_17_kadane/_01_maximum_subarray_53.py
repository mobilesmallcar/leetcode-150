#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LeetCode 53: 最大子数组和
https://leetcode.cn/problems/maximum_subarray/

所属模块: 17_kadane
"""

from typing import List


class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        max_sum = float('-inf')
        current = 0
        for num in nums:
            current = max(num, current + num)
            max_sum = max(max_sum, current)
        return max_sum
