#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LeetCode 21: 合并两个有序链表
https://leetcode.cn/problems/merge_two_sorted_lists/

所属模块: 08_linkedlist
"""
#解题思路，首先进来问自己是否需要判断头部为空，是什么操作 ---
#所以step-1(确定边界条件) 无边界，在循环里可以判断，正常遍历即可
#step2(确定操作目标) 是写入操作 需要虚拟头节点
#step3(确定循环条件) 当两个都存在的时候才遍历，否则的话，加在后面就行
#step4(确定方法) 谁大用谁，题目好像如果等于l1优先用
#step5(返回结果) return dummy.next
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
            if list1.val < list2.val:
                curr.next = ListNode(list1.val)
                list1 = list1.next
            else:
                curr.next = ListNode(list2.val)
                list2 = list2.next
            curr = curr.next
        curr.next = list1 or list2
        return dummy.next

