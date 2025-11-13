#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LeetCode 92: 反转链表 II
https://leetcode.cn/problems/reverse_linked_list_ii/

所属模块: 08_linkedlist
"""

from typing import List, Optional

#解题思路，首先进来问自己是否需要判断头部为空，是什么操作 ---
#所以step-1(确定边界条件) 如果left ==right 那么不需要反转，关于head因为如果为空的话 left无意义，其实不加也行，只是逻辑更加严谨
#step2(确定操作目标) 是写入操作 需要虚拟头节点
#step3(确定循环条件) right-left 确定循环左边界 和循环指针
#step4(确定方法) 用头插法 ,😎😎😎易错点:为什么不用curr = curr.next
#step5(返回结果) return dummy.next
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def reverseBetween(self, head: ListNode, left: int, right: int) -> ListNode:
        if not head or right == left:# or right == left非必须
            return head

        dummy = ListNode(0)
        dummy.next = head
        prev = dummy

        for _ in range(left - 1):
            prev = prev.next

        curr = prev.next
        for _ in range(right - left):
            curr_next = curr.next
            curr.next = curr_next.next
            curr_next.next = prev.next
            prev.next = curr_next
        return dummy.next
