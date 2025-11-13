#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LeetCode 106: 从中序与后序遍历序列构造二叉树
https://leetcode.cn/problems/construct_binary_tree_from_inorder_and_postorder_traversal/

所属模块: 09_binary_tree
"""

from typing import List, Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def buildTree(self, inorder: List[int], postorder: List[int]) -> Optional[TreeNode]:
        def build(inorder_left, inorder_right, postorder_left, postorder_right):
            nonlocal map_inorder
            if inorder_left > inorder_right:
                return None

            root = TreeNode(postorder[postorder_right])
            root_index = map_inorder.get(root.val)

            left_size = root_index - inorder_left

            root.left = build(inorder_left, root_index - 1, postorder_left, postorder_left + left_size)
            root.right = build(root_index + 1, inorder_right, postorder_left + left_size + 1, postorder_right - 1)

            return root

        n = len(inorder)
        map_inorder = {value: i for i, value in enumerate(inorder)}
        return build(0, n - 1, 0, n - 1)
