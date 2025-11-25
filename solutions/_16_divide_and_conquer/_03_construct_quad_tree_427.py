#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LeetCode 427: 建立四叉树
https://leetcode.cn/problems/construct_quad_tree/

所属模块: 16_divide_and_conquer
"""

from typing import List


class Node:
    def __init__(self, val, isLeaf, topLeft, topRight, bottomLeft, bottomRight):
        self.val = val
        self.isLeaf = isLeaf
        self.topLeft = topLeft
        self.topRight = topRight
        self.bottomLeft = bottomLeft
        self.bottomRight = bottomRight


class Solution:
    def construct(self, grid: List[List[int]]) -> 'Node':

        n = len(grid)

        def build(r, c, size):

            first_val = grid[r][c]
            all_same = True
            for i in range(r, r + size):
                for j in range(c, c + size):
                    if grid[i][j] != first_val:
                        all_same = False
                        break
                if not all_same:
                    break

            if all_same:
                return Node(val=first_val == 1, isLeaf=True)
            half = size // 2
            topLeft = build(r, c, half)
            topRight = build(r, c + half, half)
            bottomLeft = build(r + half, c, half)
            bottomRight = build(r + half, c + half, half)

            return Node(val=True, isLeaf=False, topLeft=topLeft, topRight=topRight, bottomLeft=bottomLeft,
                        bottomRight=bottomRight)

        return build(0, 0, n)
