#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LeetCode 108: 将有序数组转换为二叉搜索树
https://leetcode.cn/problems/convert_sorted_array_to_binary_search_tree/

所属模块: 16_divide_and_conquer
"""

from typing import List, Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def sortedArrayToBST(self, nums: List[int]) -> Optional[TreeNode]:
        def build(left, right):
            if left > right:
                return None
            mid = (left + (right - left)) // 2
            root = TreeNode(nums[mid])
            root.left = build(left, mid - 1)
            root.right = build(mid + 1, right)
            return root

        return build(0, len(nums) - 1)
