#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LeetCode 530: 二叉搜索树的最小绝对差
https://leetcode.cn/problems/minimum_absolute_difference_in_bst/

所属模块: 11_binary_search_tree
"""

from typing import List, Optional

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def getMinimumDifference(self, root: Optional[TreeNode]) -> int:

        prev = None
        min_val = float('inf')

        def dfs(node):
            nonlocal prev, min_val  # 👈 关键！声明使用外层变量
            if not node:
                return
            if prev is not None:
                min_val = min(min_val, node.val - prev)
            prev = node.val
            dfs(node.left)
            dfs(node.right)

        dfs(root)
        return min_val

if __name__ == '__main__':
    so = Solution()
    # [4,9,0,5,1]
    tree = TreeNode(4)
    tree.left = TreeNode(2)
    tree.right = TreeNode(6)
    tree.left.left = TreeNode(1)
    tree.left.right = TreeNode(3)
    result = so.getMinimumDifference(tree)
    print(result)