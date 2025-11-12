#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LeetCode 104: 二叉树的最大深度
https://leetcode.cn/problems/maximum_depth_of_binary_tree/

所属模块: 09_binary_tree
"""

from typing import List, Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        return max(self.maxDepth(root.left), self.maxDepth(root.right)) + 1
