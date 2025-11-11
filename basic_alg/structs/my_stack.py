class Stack:
    def __init__(self):
        self.__size = 0
        self.__item = []

    @property
    def size(self):
        return self.__size

    def is_empty(self):
        return self.__size == 0

    def push(self,data):
        self.__item.append(data)
        self.__size += 1

    def pop(self):
        if self.is_empty():
            raise Exception("栈空")
        item = self.__item[-1]
        del self.__item[self.__size-1]
        self.__size -= 1
        return item

    def peek(self):
        if self.is_empty():
            raise Exception("栈空")
        return self.__item[self.__size-1]