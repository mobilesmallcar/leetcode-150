#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LeetCode 138: 随机链表的复制
https://leetcode.cn/problems/copy_list_with_random_pointer/

所属模块: 08_linkedlist
"""

#解题思路，首先进来问自己是否需要判断头部为空，是什么操作 ---
#所以step-1(确定边界条件) 无边界，在循环里可以判断，正常遍历即可，-在最后返回的时候，头节点是通过哈希得到得到如果不存在，哈希表会报错，所以需要判空或者赋值默认值
#step2(确定操作目标) 是写入操作 需要虚拟头节点 -但因为head节点可以用哈希表进行返回，所以不在创建
#step3(确定循环条件) 1.求size while curr 2.while curr
#step4(确定方法) 用哈希表(通俗易懂-本题使用)或者用😎😎交错链表（空间复杂度1）
#step5(返回结果) return dummy.next
from typing import List, Optional


class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random



class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        old_to_new = {None:None}
        curr = head
        while curr:
            old_to_new[curr] = Node(curr.val)
            curr = curr.next
        curr = head
        while curr:
            node = old_to_new[curr]
            node.random = old_to_new[curr.random]
            node.next = old_to_new[curr.next]
            curr = curr.next
        return old_to_new[head]

