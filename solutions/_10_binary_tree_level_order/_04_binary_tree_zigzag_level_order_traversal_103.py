#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LeetCode 103: 二叉树的锯齿形层序遍历
https://leetcode.cn/problems/binary_tree_zigzag_level_order_traversal/

所属模块: 10_binary_tree_level_order
"""
from collections import deque
from typing import List, Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def zigzagLevelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
        queue = deque([root])
        result = []
        isorder = False
        size = 0
        while queue:
            level = []
            isorder = not isorder
            size += 1
            for _ in range(len(queue)):
                node = queue.popleft()
                level.append(node.val)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)

            result.append(level if isorder else level[::-1])
        return result
