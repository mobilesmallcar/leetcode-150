#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LeetCode 117: 填充每个节点的下一个右侧节点指针 II
https://leetcode.cn/problems/populating_next_right_pointers_in_each_node_ii/

所属模块: 09_binary_tree
"""
from collections import deque
from typing import List


class Node:
    def __init__(self, val: int = 0, left: 'Node' = None, right: 'Node' = None, next: 'Node' = None):
        self.val = val
        self.left = left
        self.right = right
        self.next = next


class Solution:
    def connect(self, root: 'Node') -> 'Node':
        if not root:
            return root

        queue = deque([root])
        while queue:
            queue_size = len(queue)
            prev = None
            for _ in range(queue_size):
                node = queue.popleft()
                if prev:
                    prev.next = node
                prev = node
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            if prev:
                prev.next = None
        return root
