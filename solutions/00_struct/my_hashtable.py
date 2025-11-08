class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.next = None


class HashTable:
    def __init__(self):
        self.__capacity = 8
        self.__size = 0
        self.__load_factor = 0.7
        self.__table = [None] * self.__capacity

    @property
    def size(self):
        return self.__size

    def is_empty(self):
        return self.__size == 0

    def display(self):
        for i, node in enumerate(self.__table):
            print(f'Index {i}:', end='')
            current = node
            while current:
                print(f"({current.key}, {current.value}) ->", end='')
                current = current.next
            print('None')
        print()

    def __hash(self, key):
        return hash(key) % self.__capacity

    def __grow(self):
        self.__capacity = self.__capacity * 2
        self.__table, old_table = [None] * self.__capacity, self.__table
        self.__size = 0

        for node in old_table:
            current = node
            while current:
                self.put(current.key, current.value)
                current = current.next

    # 先看是否需要扩容可能是新增，可能是修改，看值有没有
    def put(self, key, value):
        if self.__size / self.__capacity > self.__load_factor:
            self.__grow()

        index = self.__hash(key)
        new_node = Node(key,value)
        if self.__table[index] is None:
            self.__table[index] = new_node
        else:
            current = self.__table[index]
            while current:
                if current.key == key:
                    current.value = value
                    return
                if not current.next:
                    break
                current = current.next
            current.next = new_node
        self.__size += 1

    def remove(self,key):
        index = self.__hash(key)
        current = self.__table[index]
        prev = None

        while current:
            if current.key == key:
                if prev:
                    prev.next = current.next
                else:
                    self.__table[index] = current.next
                self.__size -= 1
                return True
            prev = current
            current = current.next
        return False

    def get(self,key):
        index = self.__hash(key)
        current = self.__table[index]

        while current:
            if current.key == key:
                return current.value
            current = current.next
        return None


