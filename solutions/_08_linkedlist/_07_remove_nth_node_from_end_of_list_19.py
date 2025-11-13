#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LeetCode 19: 删除链表的倒数第 N 个结点
https://leetcode.cn/problems/remove_nth_node_from_end_of_list/

所属模块: 08_linkedlist
"""
#解题思路，首先进来问自己是否需要判断头部为空，是什么操作 ---
#所以step-1(确定边界条件) 无
#step2(确定操作目标) 是删除操作 需要虚拟头节点
#step3(确定循环条件) 因为要让快指针到最后就行，所以判断fast.next
#step4(确定方法) 快慢指针(本题使用)，和遍历两边(确定删除的前一个元素)
#step5(返回结果) return dummy.next
from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode(0,head)
        fast = slow = dummy

        for _ in range(n):
            fast = fast.next

        while fast.next:
            fast = fast.next
            slow = slow.next

        slow.next = slow.next.next
        return dummy.next