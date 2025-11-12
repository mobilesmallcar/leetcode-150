#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LeetCode 226: 翻转二叉树
https://leetcode.cn/problems/invert_binary_tree/

所属模块: 09_binary_tree
"""
from collections import deque
from typing import List, Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if not root:
            return None
        root.left, root.right = self.invertTree(root.right), self.invertTree(root.left)
        return root
        # if not root:
        #     return root
        #
        # queue = deque([root])
        # while queue:
        #     node = queue.popleft()
        #     # 交换左右子节点
        #     node.left, node.right = node.right, node.left
        #
        #     # 将非空子节点加入队列
        #     if node.left:
        #         queue.append(node.left)
        #     if node.right:
        #         queue.append(node.right)
        #
        # return root
