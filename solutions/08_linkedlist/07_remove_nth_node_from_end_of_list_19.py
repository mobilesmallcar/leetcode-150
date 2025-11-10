#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LeetCode 19: 删除链表的倒数第 N 个结点
https://leetcode.cn/problems/remove_nth_node_from_end_of_list/

所属模块: 08_linkedlist
"""

from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        size = 0
        curr = head
        while curr:
            curr = curr.next
            size += 1

        dummy = ListNode(0)
        dummy.next = head
        curr = dummy
        for _ in range(size - n):
            curr = curr.next

        curr.next = curr.next.next
        return dummy.next