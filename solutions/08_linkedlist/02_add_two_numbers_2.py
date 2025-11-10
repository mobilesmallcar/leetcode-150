#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LeetCode 2: 两数相加
https://leetcode.cn/problems/add_two_numbers/

所属模块: 08_linkedlist
"""

from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        carry = False
        dummy = ListNode(0)
        curr = dummy
        while l1 or l2 or carry:
            a_val = l1.val if l1 else 0
            b_val = l2.val if l2 else 0

            sum = a_val + b_val + carry
            carry = sum // 10

            curr.next = ListNode(sum % 10)
            curr = curr.next
            if l1: l1 = l1.next
            if l2: l2 = l2.next

        return dummy.next
