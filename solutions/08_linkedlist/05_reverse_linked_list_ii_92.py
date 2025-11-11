#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LeetCode 92: 反转链表 II
https://leetcode.cn/problems/reverse_linked_list_ii/

所属模块: 08_linkedlist
"""

from typing import List, Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def reverseBetween(self, head: ListNode, left: int, right: int) -> ListNode:
        if not head or right == left:# or right == left非必须
            return head

        dummy = ListNode(0)
        dummy.next = head
        prev = dummy

        for _ in range(left - 1):
            prev = prev.next

        curr = prev.next
        for _ in range(right - left):
            curr_next = curr.next
            curr.next = curr_next.next
            curr_next.next = prev.next
            prev.next = curr_next
        return dummy.next
