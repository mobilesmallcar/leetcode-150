#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LeetCode 82: 删除排序链表中的重复元素 II
https://leetcode.cn/problems/remove_duplicates_from_sorted_list_ii/

所属模块: 08_linkedlist
"""

#解题思路，首先进来问自己是否需要判断头部为空，是什么操作 ---
#所以step-1(确定边界条件) 无
#step2(确定操作目标) 是删除操作 需要虚拟头节点
#step3(确定循环条件) 因为要让慢指针到最后就行，所以判断last.next，这样也确保了慢指针的最后指向
#step4(确定方法) 快慢指针，慢指针进行指向下一个元素，快指针指到重复元素最后一个元素
#step5(返回结果) return dummy.next
from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def deleteDuplicates(self, head: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(0,head)
        prev = dummy

        while prev.next:
            curr = prev.next
            if curr.next and curr.val == curr.next.val:
                while curr.next and curr.val== curr.next.val:
                    curr = curr.next
                prev.next = curr.next
            else:
                prev = curr
        return dummy.next
