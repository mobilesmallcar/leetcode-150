#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LeetCode 19: 删除链表的倒数第 N 个结点
https://leetcode.cn/problems/remove_nth_node_from_end_of_list/

所属模块: 08_linkedlist
"""

from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        size = 0
        curr = head
        while curr:
            curr = curr.next
            size += 1

        dummy = ListNode(0)
        dummy.next = head
        curr = dummy
        for _ in range(size - n):
            curr = curr.next

        curr.next = curr.next.next
        return dummy.next

def list_to_linkedlist(lst):
    dummy = ListNode(0)
    curr = dummy
    for val in lst:
        curr.next = ListNode(val)
        curr = curr.next
    return dummy.next

def linkedlist_to_list(head):
    res = []
    while head:
        res.append(head.val)
        head = head.next
    return res


if __name__ == "__main__":
    sol = Solution()

    # 测试1: [1,2,3,4,5], n=2 → [1,2,3,5]
    head = list_to_linkedlist([1, 2, 3, 4, 5])
    result = sol.removeNthFromEnd(head, 2)
    print("测试1:", linkedlist_to_list(result))  # [1, 2, 3, 5]

    # 测试2: [1], n=1 → []
    head = list_to_linkedlist([1])
    result = sol.removeNthFromEnd(head, 1)
    print("测试2:", linkedlist_to_list(result))  # []

    # 测试3: [1,2], n=1 → [1]
    head = list_to_linkedlist([1, 2])
    result = sol.removeNthFromEnd(head, 1)
    print("测试3:", linkedlist_to_list(result))  # [1]

    # 测试4: [1,2], n=2 → [2]（删除头节点）
    head = list_to_linkedlist([1, 2])
    result = sol.removeNthFromEnd(head, 2)
    print("测试4:", linkedlist_to_list(result))  # [2]

    # 测试5: [1,2,3,4,5], n=5 → [2,3,4,5]（删除头节点）
    head = list_to_linkedlist([1, 2, 3, 4, 5])
    result = sol.removeNthFromEnd(head, 5)
    print("测试5:", linkedlist_to_list(result))