#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LeetCode 61: 旋转链表
https://leetcode.cn/problems/rotate_list/

所属模块: 08_linkedlist
"""

from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def rotateRight(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        if not head or not head.next:
            return head
        tail = head
        size = 1
        while tail.next:
            tail = tail.next
            size += 1
        tail.next = head

        k %= size
        curr = head
        for i in range(size - k - 1):
            curr = curr.next

        new_head = curr.next
        curr.next = None
        return new_head