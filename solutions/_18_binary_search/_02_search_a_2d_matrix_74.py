#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LeetCode 74: 搜索二维矩阵
https://leetcode.cn/problems/search_a_2d_matrix/

所属模块: 18_binary_search
"""

from typing import List


class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:

        left, right = 0, len(matrix) - 1
        n = len(matrix[0])

        while left <= right:
            mid = (left + right) // 2

            if matrix[mid][-1] < target:
                left = mid + 1
            elif matrix[mid][0] > target:
                right = mid - 1
            else:
                return self.binary_search(matrix[mid], 0, n - 1, target)
        return False

    def binary_search(self, arr, left, right, target):
        while left <= right:
            mid = (left + right) // 2
            if arr[mid] == target:
                return True
            elif arr[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        return False
