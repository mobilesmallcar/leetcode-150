#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LeetCode 114: 二叉树展开为链表
https://leetcode.cn/problems/flatten_binary_tree_to_linked_list/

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
    def flatten(self, root: Optional[TreeNode]) -> None:
        if not root:
            return root
        result = []
        def dfs(node):
            if node:
                result.append(node)
                if node.left:
                    dfs(node.left)
                if node.right:
                    dfs(node.right)
        dfs(root)
        for i in range(len(result)-1):
            result[i].left = None
            result[i].right = result[i+1]
        #不需要处理最后一个元素，因为本来就是叶子节点
        return result[0]


