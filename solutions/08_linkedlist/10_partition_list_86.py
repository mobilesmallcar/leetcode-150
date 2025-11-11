#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LeetCode 86: 分隔链表
https://leetcode.cn/problems/partition_list/

所属模块: 08_linkedlist
"""

#解题思路，首先进来问自己是否需要判断头部为空，是什么操作 ---
#所以step-1(确定边界条件) 如果head不存在，那么遍历不了下一个next所以需要判断下
#step2(确定操作目标) 遍历但是需要返回头节点，所以需要虚拟节点
#step3(确定循环条件) 遍历到最后一位
#step4(确定方法) 头尾连接，断环() 因为k可能大于size 所以 需要先遍历一遍
#step5(返回结果) return dummy.next
from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def partition(self, head: Optional[ListNode], x: int) -> Optional[ListNode]:
        small = small_dummy = ListNode(0)
        big = big_dummy = ListNode(0)

        while head:
            if x > head.val:
                small.next = head
                small = small.next
            else:
                big.next = head
                big = big.next
            head = head.next
        big.next = None
        small.next = big_dummy.next
        return small_dummy.next
