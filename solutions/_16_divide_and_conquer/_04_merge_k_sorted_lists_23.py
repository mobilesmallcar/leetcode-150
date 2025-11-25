#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LeetCode 23: 合并 K 个升序链表
https://leetcode.cn/problems/merge_k_sorted_lists/

所属模块: 16_divide_and_conquer
"""

from typing import List, Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:

        if not lists:
            return None
        if len(lists) == 1:
            return lists[0]
        mid = len(lists) // 2
        left = self.mergeKLists(lists[:mid])
        right = self.mergeKLists(lists[mid:])

        return self._merge(left, right)

    def _merge(self, l1, l2):
        if not l1:
            return l2

        if not l2:
            return l1

        dummy = ListNode(0)
        curr = dummy
        while l1 and l2:
            if l1.val < l2.val:
                curr.next = l1
                l1 = l1.next
            else:
                curr.next = l2
                l2 = l2.next
            curr = curr.next
        curr.next = l1 or l2
        return dummy.next
