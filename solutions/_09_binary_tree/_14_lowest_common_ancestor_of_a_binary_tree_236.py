#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LeetCode 236: 二叉树的最近公共祖先
https://leetcode.cn/problems/lowest_common_ancestor_of_a_binary_tree/

所属模块: 09_binary_tree
"""

from typing import List


class TreeNode:
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        if not root or root == p or root == q:
            return root

        left = self.lowestCommonAncestor(root.left, p, q)
        right = self.lowestCommonAncestor(root.right, p, q)

        if left and right:
            return root

        return left or right

    # [3,5,1,6,2,0,8,null,null,7,4]

if __name__ == '__main__':
    so = Solution()
    q = TreeNode(5)
    p = TreeNode(4)
    tree = TreeNode(3)
    tree.left = TreeNode(5)
    tree.left = q
    tree.right = TreeNode(1)
    tree.left.left = TreeNode(6)
    tree.left.right = TreeNode(2)
    tree.right.left = TreeNode(0)
    tree.right.right = TreeNode(8)
    tree.left.right.left = TreeNode(7)
    tree.left.right.right = TreeNode(4)
    tree.left.right.right = p

    # tree.left = p
    # tree.left.right.right = q
    result = so.lowestCommonAncestor(tree,p,q)
    print(result.val)