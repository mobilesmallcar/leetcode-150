#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LeetCode 141: 环形链表
https://leetcode.cn/problems/linked_list_cycle/

所属模块: 08_linkedlist
"""
# 解题思路，首先进来问自己是否需要判断头部为空，是什么操作 ---  因为是遍历操作，需要提前对下一个元素进行读取，所以需要
# 所以step-1(确定边界条件)   判断头部和下一个节点
# step2(确定操作目标) 是读取操作，直接用head就行,不需要虚拟头节点
# step3(确定循环条件) 因为需要判断当前节点和下一节点 所以 循环判断条件确认
# step4(确定方法) 使用 😎😎快慢指针 无非两种情况 1.环形的，快指针会追上慢指针 2.fast抵达最后(非环形)
# step5(返回结果) return
from typing import Optional


class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None


class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        if not head or not head.next: #or not head.next非必须
            return False

        slow = fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow == fast:
                return True
        return False
