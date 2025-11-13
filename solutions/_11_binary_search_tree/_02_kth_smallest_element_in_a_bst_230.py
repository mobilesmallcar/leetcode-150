#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LeetCode 230: 二叉搜索树中第 K 小的元素
https://leetcode.cn/problems/kth_smallest_element_in_a_bst/

所属模块: 11_binary_search_tree
"""

from typing import List, Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        self.k_num = None
        self.i = 1

        def inorder(node,k):
            if not node:
                return
            inorder(node.left,k)
            if self.i == k:
                return node.val
            self.i += 1
            inorder(node.right,k)
        return inorder(root,k)
if __name__ == '__main__':
    so = Solution()
    # [4,9,0,5,1]
    tree = TreeNode(3)
    tree.left = TreeNode(1)
    tree.right = TreeNode(2)
    # tree.left.left = TreeNode(None)
    tree.left.right = TreeNode(2)
    result = so.kthSmallest(tree,1)
    print(result)