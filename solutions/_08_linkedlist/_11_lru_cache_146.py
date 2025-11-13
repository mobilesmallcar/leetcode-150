#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LeetCode 146: LRU 缓存
https://leetcode.cn/problems/lru_cache/

所属模块: 08_linkedlist
"""

from typing import List


class Node:
    def __init__(self, key=0, val=0):
        self.key = key
        self.val = val
        self.prev = None
        self.next = None


class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}
        self.head = Node()
        self.tail = Node()
        self.head.next = self.tail
        self.tail.prev = self.head

    def __add_to_head(self, node):
        node.prev = self.head
        node.next = self.head.next
        self.head.next.prev = node
        self.head.next = node
        # node.next.prev = node

    def __remove_node(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev

    def __move_to_head(self, node):
        self.__remove_node(node)
        self.__add_to_head(node)

    def __pop_tail(self):
        last = self.tail.prev
        self.__remove_node(last)
        return last
        # self.head.prev = self.tail.prev
        # self.tail.prev.next = self.head

    def put(self, key, value) -> None:
        if key in self.cache:
            node = self.cache[key]
            node.val = value
            self.__move_to_head(node)
        else:
            node = Node(key, value)
            self.cache[key] = node
            self.__add_to_head(node)
            if len(self.cache) > self.capacity:
                last = self.__pop_tail()
                del self.cache[last.key]

    def get(self, key):
        if key not in self.cache:
            return -1
        node = self.cache[key]
        self.__add_to_head(node)
        return node.val


