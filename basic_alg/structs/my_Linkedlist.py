#链表实现
#todo 切片
#todo 类型
class Node:
    def __init__(self,data,next=None):
        self.data = data
        self.next = next

class LinkedList:
    def __init__(self):
        self.__head = None
        self.__size = 0

    @property
    def size(self):
        return self.__size

    def __str__(self):
        result = []
        current = self.__head
        while current:
            result.append(str(current.data))
            current = current.next
        return "->".join(result)

    def __iter__(self):
        current = self.__head
        while current:
            yield current.data
            current = current.next

    def __len__(self):
        return self.__size

    def __getitem__(self, index):
        if index < 0:
            index += self.__size
        if index < 0 or index >= self.__size:
            raise IndexError("index out of range")
        return self.findId(index)

    def isEmpty(self):
        return self.__size == 0

    def insert(self,index,data):
        if index < 0 or index > self.__size:
            raise IndexError("index out of range")
        if index == 0:
            self.__head = Node(data,self.__head)
        else:
            node = self.__head
            for i in range(index-1):
                node = node.next
            node.next = Node(data,node.next)
        self.__size += 1

    def append(self, data):
        self.insert(self.__size,data)

    def remove(self,index):
        if index < 0 or index >= self.__size:
            raise IndexError("index out of range")
        if index == 0:
            self.__head = self.__head.next
        else:
            current = self.__head
            for i in range(index-1):
                current = current.next
            current.next = current.next.next
        self.__size -= 1

    def findId(self,index):
        if index < 0 or index >= self.__size:
            raise IndexError("index out of range")
        node = self.__head
        for i in range(index):
            node = node.next
        return node.data

    def set(self,index,data):
        if index < 0 or index >= self.__size:
            raise IndexError("index out of range")
        node = self.__head
        for i in range(index):
            node = node.next
        node.data = data

    def find(self,data):
        node = self.__head
        while node:
            if node.data == data:
                return True
            node = node.next
        return False

    # def foreach(self,func):
    #     node = self.__head
    #     while node:
    #         func(node.data)
    #         node = node.next


    def foreach(self, func):
        for data in self:  # 利用 __iter__
            func(data)

