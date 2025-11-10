#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LeetCode 82: 删除排序链表中的重复元素 II
https://leetcode.cn/problems/remove_duplicates_from_sorted_list_ii/

所属模块: 08_linkedlist
"""
from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def deleteDuplicates(self, head: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(0)
        dummy.next = head
        prev = dummy

        while prev.next:
            curr = prev.next
            if curr.next and curr.val == curr.next.val:
                while curr.next and curr.val== curr.next.val:
                    curr = curr.next
                prev.next = curr.next
            else:
                prev = prev.next

        return dummy.next
