#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LeetCode 105: 从前序与中序遍历序列构造二叉树
https://leetcode.cn/problems/construct_binary_tree_from_preorder_and_inorder_traversal/

所属模块: 09_binary_tree
"""

from typing import List, Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        def build(preorder_left, preorder_right, inorder_left, inorder_right) -> Optional[TreeNode]:
            if preorder_left > preorder_right:
                return None
            # 找到根节点在中序遍历的索引位置
            root = TreeNode(preorder[preorder_left])
            root_index = map_inorder.get(root.val)

            # 如何确立左子节点数量 == 根节点索引
            left_size = root_index - inorder_left

            # 递归构建左右子树
            root.left = build(preorder_left + 1,
                              preorder_left + left_size,
                              inorder_left,
                              root_index - 1)
            root.right = build(preorder_left + left_size + 1,
                               preorder_right,
                               root_index + 1,
                               inorder_right)
            return root

        # 方便后续通过根节点查找左节点
        map_inorder = {node: i for i, node in enumerate(inorder)}
        n = len(preorder)
        return build(0, n - 1, 0, n - 1)
