#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LeetCode 124: 二叉树中的最大路径和
https://leetcode.cn/problems/binary_tree_maximum_path_sum/

所属模块: 09_binary_tree
"""

from typing import List, Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        self.max_sum = float('-inf')

        def getMaxSum(node):
            if not node:
                return 0

            # 使用后续遍历，确定，三个值当中最大值，如果大于0则保留，
            left = max(0, getMaxSum(node.left))
            right = max(0, getMaxSum(node.right))

            val = left + right + node.val

            self.max_sum = max(self.max_sum, val)

            return node.val + max(left, right)

        getMaxSum(root)
        return self.max_sum
