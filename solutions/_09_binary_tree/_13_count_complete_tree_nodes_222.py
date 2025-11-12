#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LeetCode 222: 完全二叉树的节点个数
https://leetcode.cn/problems/count_complete_tree_nodes/

所属模块: 09_binary_tree
"""

from typing import List, Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def countNodes(self, root: Optional[TreeNode]) -> int:
        if not root: return 0

        return 1 + self.countNodes(root.left) + self.countNodes(root.right)