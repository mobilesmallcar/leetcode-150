#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LeetCode 199: 二叉树的右视图
https://leetcode.cn/problems/binary_tree_right_side_view/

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
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []
        queue = deque([root])
        result = []
        i = 0
        while queue:
            queue_size = len(queue)
            result.append(None)
            for i in range(queue_size):
                node = queue.popleft()
                if node:
                    result[-1] = node.val
                    if node.left:
                        queue.append(node.left)
                    if node.right:
                        queue.append(node.right)
        return result

