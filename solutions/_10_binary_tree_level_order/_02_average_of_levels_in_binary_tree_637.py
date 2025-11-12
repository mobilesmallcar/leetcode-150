#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LeetCode 637: 二叉树的层平均值
https://leetcode.cn/problems/average_of_levels_in_binary_tree/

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
    def averageOfLevels(self, root: Optional[TreeNode]) -> List[float]:
        if not root:
            return 0
        queue = deque([root])
        result = []
        while queue:
            level = 0
            queue_size = len(queue)
            sum = 0
            for _ in range(queue_size):
                node = queue.popleft()
                # if node:
                sum += node.val
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            result.append(sum / queue_size)
        return result
