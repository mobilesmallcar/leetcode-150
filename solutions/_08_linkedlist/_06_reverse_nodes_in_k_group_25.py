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


class Solution:
    def reverseKGroup(self, head: ListNode, k: int) -> ListNode:
        # 辅助函数：反转 [start, end) 区间的链表（左闭右开）
        def reverse(start, end):
            prev = end
            curr = start
            while curr != end:
                next_node = curr.next
                curr.next = prev
                prev = curr
                curr = next_node
            return prev  # 返回新的头节点

        dummy = ListNode(0)
        dummy.next = head
        prev_group = dummy  # prev_group 指向上一组的尾

        while True:
            # 1. 检查是否有 k 个节点
            tail = prev_group
            for _ in range(k):
                tail = tail.next
                if not tail:  # 不足 k 个，直接返回
                    return dummy.next

            # 2. 记录下一组的开始
            next_group = tail.next

            # 3. 反转当前组 [prev_group.next, tail]
            new_head = reverse(prev_group.next, next_group)

            # 4. 连接：上一组的尾 → 新头，旧头 → 下一组的头
            old_head = prev_group.next  # 反转前的头，反转后变成尾
            prev_group.next = new_head
            old_head.next = next_group

            # 5. 移动 prev_group 到当前组的尾
            prev_group = old_head

# #采用递归其进行翻转，提前用指针看是否会超出最后一位
# class Solution:
#     def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
#         if not head or k == 1:
#             return head
#         dummy = ListNode(0)
#         dummy.next = head
#
#         def reverseK(prev):
#             curr = prev.next
#             check_curr = curr
#             for _ in range(k - 1):
#                 if not check_curr:  # 先检查，再 next（防止 None.next）
#                     return
#                 check_curr = check_curr.next
#             if not check_curr:  # 循环结束后再检查一次
#                 return
#             for _ in range(k-1):
#                 next_node = curr.next
#                 curr.next = next_node.next
#                 next_node.next = prev.next
#                 prev.next = next_node
#             reverseK(curr)
#         reverseK(dummy)
#         return dummy.next
