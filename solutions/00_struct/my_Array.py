"""
    实现数组方法
"""
class Array:
    def __init__(self):
        self.__capacity = 8
        self.__size = 0
        self.__items = [0] * self.__capacity

    def size(self):
        return self.__size

    def is_empty(self):
        return self.__size == 0

    def __str__(self):
        result = '['
        for i in range(self.__size):
            result += str(self.__items[i])
            if i < self.__size - 1:
                result += ', '
        return result + ']'

    def __grow(self):
        self.__capacity *= 2
        new_items = [0] * self.__capacity
        for i in range(self.__size):
            new_items[i] = self.__items[i]
        self.__items = new_items

    def insert(self, index, value):
        if index < 0 or index > self.__size:
            raise IndexError('index out of range')
        if self.__size == self.__capacity:
            self.__grow()
        # 修正循环范围
        for i in range(self.__size, index, -1):
            self.__items[i] = self.__items[i - 1]
        self.__items[index] = value
        self.__size += 1

    def append(self, value):
        if self.__size == self.__capacity:
            self.__grow()
        self.__items[self.__size] = value
        self.__size += 1

    def remove(self, index):
        if index < 0 or index >= self.__size:
            raise IndexError('index out of range')
        # 修正循环范围
        for i in range(index, self.__size - 1):
            self.__items[i] = self.__items[i + 1]
        self.__size -= 1

    def find(self, index):
        if index < 0 or index >= self.__size:
            raise IndexError('index out of range')
        return self.__items[index]

    def set(self, index, value):
        if index < 0 or index >= self.__size:
            raise IndexError('index out of range')
        self.__items[index] = value

    def by_item_of(self, item):
        for i in range(self.__size):  # 只需要遍历到 size
            if self.__items[i] == item:
                return i
        return -1