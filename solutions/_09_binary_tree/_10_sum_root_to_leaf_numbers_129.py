#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LeetCode 129: 求根节点到叶节点数字之和
https://leetcode.cn/problems/sum_root_to_leaf_numbers/

所属模块: 09_binary_tree
"""
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def sumNumbers(self, root: Optional[TreeNode]) -> int:

        def dfs(node, val):
            if not node:
                return 0
            if not node.left and not node.right:
                return node.val + val
            return dfs(node.left, 10 * (val + node.val)) + dfs(node.right, 10 * (val + node.val))

        return dfs(root, 0)
