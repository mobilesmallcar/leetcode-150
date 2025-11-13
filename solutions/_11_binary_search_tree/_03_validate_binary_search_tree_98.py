#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LeetCode 98: 验证二叉搜索树
https://leetcode.cn/problems/validate_binary_search_tree/

所属模块: 11_binary_search_tree
"""

from typing import List, Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        # 错误代码，由于很容易出粗，暂时保留，以便后续意识到错误
        # def dfs(node,val):
        #     if not node:
        #         return True
        #     if node.left:
        #         if node.left.val >= val:
        #             return False
        #     if node.right:
        #         if node.right.val <= val:
        #             return False
        #     return dfs(node.left,node.val) and dfs(node.right,node.val)
        # return dfs(root,root.val)
        #正确代码，(还可以使用二叉树的中序遍历，查看值是否逐项递增，暂只提供思路...)
        def validate(node,min_val,max_val):
            if not node:
                return True
            if node.val <= min_val or node.val >=max_val:
                return False
            return validate(node.left,min_val,node.val) and validate(node.right,node.val,max_val)
        return validate(root,float('-inf'),float('inf'))