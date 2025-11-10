#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LeetCode 82: 删除排序链表中的重复元素 II
https://leetcode.cn/problems/remove_duplicates_from_sorted_list_ii/

所属模块: 08_linkedlist
"""
from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def deleteDuplicates(self, head: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(0)
        dummy.next = head
        prev = dummy

        while prev.next:
            curr = prev.next
            if curr.next and curr.val == curr.next.val:
                while curr.next and curr.val== curr.next.val:
                    curr = curr.next
                prev.next = curr.next
            else:
                prev = prev.next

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

    # 测试1: [1,2,3,3,4,4,5] → [1,2,5]
    head = list_to_linkedlist([1, 2, 3, 3, 4, 4, 5])
    result = sol.deleteDuplicates(head)
    print("测试1:", linkedlist_to_list(result))  # [1, 2, 5]

    # 测试2: [1,1,1,2,3] → [2,3]
    head = list_to_linkedlist([1, 1, 1, 2, 3])
    result = sol.deleteDuplicates(head)
    print("测试2:", linkedlist_to_list(result))  # [2, 3]

    # 测试3: [1,1] → []
    head = list_to_linkedlist([1, 1])
    result = sol.deleteDuplicates(head)
    print("测试3:", linkedlist_to_list(result))  # []

    # 测试4: [1,2,3] → [1,2,3]（无重复）
    head = list_to_linkedlist([1, 2, 3])
    result = sol.deleteDuplicates(head)
    print("测试4:", linkedlist_to_list(result))  # [1, 2, 3]

    # 测试5: [] → []
    result = sol.deleteDuplicates(None)
    print("测试5:", linkedlist_to_list(result))  # []

    # 测试6: [1] → [1]
    head = list_to_linkedlist([1])
    result = sol.deleteDuplicates(head)
    print("测试6:", linkedlist_to_list(result))  # [1]

    # 测试7: [1,1,2,2] → []
    head = list_to_linkedlist([1, 1, 2, 2])
    result = sol.deleteDuplicates(head)
    print("测试7:", linkedlist_to_list(result))  # []
