#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LeetCode 173: 二叉搜索树迭代器
https://leetcode.cn/problems/binary_search_tree_iterator/

所属模块: 09_binary_tree
"""

from typing import List, Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class BSTIterator:

    def __init__(self, root: Optional[TreeNode]):
        self.index = 0
        self.root = root
        self.result = self.inorder()

    def next(self) -> int:
        val = self.result[self.index]
        self.index += 1
        return val

    def hasNext(self) -> bool:
        return self.index < len(self.result)

    def inorder(self) -> Optional[TreeNode]:
        result = []
        prev = None

        def dfs(node):
            if not node:
                return None
            dfs(node.left)
            result.append(node.val)
            dfs(node.right)

        dfs(self.root)
        return result
