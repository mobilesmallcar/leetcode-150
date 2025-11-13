#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LeetCode 61: 旋转链表
https://leetcode.cn/problems/rotate_list/

所属模块: 08_linkedlist
"""

#解题思路，首先进来问自己是否需要判断头部为空，是什么操作 ---
#所以step-1(确定边界条件) 如果head不存在，那么遍历不了下一个next所以需要判断下
#step2(确定操作目标) 是遍历列表，但需要指定头节点，所以用虚拟头节点--但是尾指针指向头节点的时候因为虚拟节点不好指向，所以暂时不要
#step3(确定循环条件) 也是遍历到最后一位就行，所以 curr.next
#step4(确定方法) 头尾连接，断环() 因为k可能大于size 所以 需要先遍历一遍
#step5(返回结果) return dummy.next
from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def rotateRight(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        if not head or not head.next:
            return head
        curr = head
        size = 1
        while curr.next:
            curr = curr.next
            size += 1
        curr.next = head

        #处理到尾巴节点
        k = k % size
        curr = head
        for _ in range(size-k-1):
            curr = curr.next

        #设置新头和断尾
        new_head = curr.next
        curr.next = None

        return new_head