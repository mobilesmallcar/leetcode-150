#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LeetCode 101: 对称二叉树
https://leetcode.cn/problems/symmetric_tree/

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
    def isSymmetric(self, root: Optional[TreeNode]) -> bool:

        if not root:
            return True
        def is_mirror(left,right):
            if not left and not right:
                return True
            if not left or not right:
                return False
            return (left.val==right.val and is_mirror(left.left,right.right) and is_mirror(left.right,right.left))
        return is_mirror(root.left,root.right)

#层次遍历或者还可以用层次遍历，反转，但要保留空节点
# class Solution:
#     def isSymmetric(self, root: Optional[TreeNode]) -> bool:
#         if not root:
#             return True
#
#         queue = deque([root.left, root.right])
#
#         while queue:
#             left = queue.popleft()
#             right = queue.popleft()
#
#             if not left and not right:
#                 continue
#             if not left or not right:
#                 return False
#             if left.val != right.val:
#                 return False
#
#             # 注意入队顺序：外侧一对，内侧一对
#             queue.append(left.left)
#             queue.append(right.right)
#             queue.append(left.right)
#             queue.append(right.left)
#
#         return True


