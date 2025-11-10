#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LeetCode 25: K 个一组翻转链表
https://leetcode.cn/problems/reverse-nodes-in-k-group/description/?envType=study-plan-v2&envId=top-interview-150

所属模块: 08_linkedlist
"""
from typing import Optional

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

#采用递归其进行翻转，提前用指针看是否会超出最后一位
class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        if not head or k == 1:
            return head
        dummy = ListNode(0)
        dummy.next = head

        def reverseK(prev):
            curr = prev.next
            check_curr = curr
            for _ in range(k - 1):
                if not check_curr:  # 先检查，再 next（防止 None.next）
                    return
                check_curr = check_curr.next
            if not check_curr:  # 循环结束后再检查一次
                return
            for _ in range(k-1):
                next_node = curr.next
                curr.next = next_node.next
                next_node.next = prev.next
                prev.next = next_node
            reverseK(curr)
        reverseK(dummy)
        return dummy.next
