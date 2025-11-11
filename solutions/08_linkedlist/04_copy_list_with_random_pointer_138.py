#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LeetCode 138: 随机链表的复制
https://leetcode.cn/problems/copy_list_with_random_pointer/

所属模块: 08_linkedlist
"""

from typing import List, Optional


class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random



class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        old_to_new = {None:None}
        curr = head
        while curr:
            old_to_new[curr] = Node(curr.val)
            curr = curr.next
        curr = head
        while curr:
            node = old_to_new[curr]
            node.random = old_to_new[curr.random]
            node.next = old_to_new[curr.next]
            curr = curr.next
        return old_to_new[head]

