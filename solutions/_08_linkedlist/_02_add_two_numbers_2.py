#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LeetCode 2: 两数相加
https://leetcode.cn/problems/add_two_numbers/

所属模块: 08_linkedlist
"""

#解题思路，首先进来问自己是否需要判断头部为空，是什么操作 ---
#所以step-1(确定边界条件) 无边界，正常遍历即可
#step2(确定操作目标) 是写入操作，需要操作投节点 需要虚拟头节点
#step3(确定循环条件) 只需要判断当前节点和 carry
#step4(确定方法) 使用临时变量，记录三数之和，(赋值给curr.next &  curr = curr.next)
#step5(返回结果) return dummy.next
from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(0)
        curr = dummy
        carry = 0
        while l1 or l2 or carry:
            sum = carry
            if l1:
                sum += l1.val
                l1 = l1.next
            if l2:
                sum += l2.val
                l2 = l2.next
            carry = sum // 10
            node = ListNode(sum % 10)

            curr.next = node
            curr = curr.next
        return dummy.next