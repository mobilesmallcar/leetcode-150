#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LeetCode 21: 合并两个有序链表
https://leetcode.cn/problems/merge_two_sorted_lists/

所属模块: 08_linkedlist
"""

from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(0)
        curr = dummy
        while list1 and list2:
            if list1.val< list2.val:
                curr.next = ListNode(list1.val)
                list1 = list1.next
            else:
                curr.next = ListNode(list2.val)
                list2 = list2.next
            curr = curr.next
        curr.next = list1 or list2
        return dummy.next

