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
        curr = head
        size = 1
        while curr.next:
            curr = curr.next
            size += 1
        curr.next = head

        #处理到尾巴节点
        k = k % size
        curr = head
        for _ in range(size-k-1):
            curr = curr.next

        #设置新头和断尾
        new_head = curr.next
        curr.next = None

        return new_head