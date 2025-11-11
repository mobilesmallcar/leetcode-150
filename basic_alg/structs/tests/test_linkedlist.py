import unittest
from basic_alg.structs.my_Linkedlist import LinkedList  # 假设你的 LinkedList 在 my_Linkedlist.py 中


class TestLinkedList(unittest.TestCase):

    def setUp(self):
        """每个测试前初始化一个空链表"""
        self.lst = LinkedList()

    def test_initial_state(self):
        """测试初始状态"""
        self.assertEqual(self.lst.size, 0)
        self.assertTrue(self.lst.isEmpty())
        self.assertEqual(str(self.lst), "")

    def test_append_and_str(self):
        """测试追加和字符串表示"""
        self.lst.append(1)
        self.lst.append(2)
        self.lst.append(3)
        self.assertEqual(str(self.lst), "1->2->3")
        self.assertEqual(self.lst.size, 3)

    def test_insert(self):
        """测试插入"""
        self.lst.insert(0, 10)      # 头部插入
        self.lst.insert(1, 20)      # 中间插入
        self.lst.insert(2, 30)      # 尾部插入
        self.assertEqual(str(self.lst), "10->20->30")

        # 在头部再次插入
        self.lst.insert(0, 5)
        self.assertEqual(str(self.lst), "5->10->20->30")

    def test_remove(self):
        """测试删除"""
        for i in [1, 2, 3, 4]:
            self.lst.append(i)

        self.lst.remove(0)   # 删除头
        self.assertEqual(str(self.lst), "2->3->4")

        self.lst.remove(1)   # 删除中间
        self.assertEqual(str(self.lst), "2->4")

        self.lst.remove(1)   # 删除尾
        self.assertEqual(str(self.lst), "2")
        self.assertEqual(self.lst.size, 1)

    def test_getitem_and_findId(self):
        """测试索引访问和 findId"""
        data = [10, 20, 30, 40]
        for x in data:
            self.lst.append(x)

        # 正索引
        for i in range(len(data)):
            self.assertEqual(self.lst[i], data[i])
            self.assertEqual(self.lst.findId(i), data[i])

        # 负索引
        self.assertEqual(self.lst[-1], 40)
        self.assertEqual(self.lst[-2], 30)

    def test_set(self):
        """测试修改元素"""
        self.lst.append(1)
        self.lst.append(2)
        self.lst.set(1, 99)
        self.assertEqual(str(self.lst), "1->99")
        self.assertEqual(self.lst[1], 99)

    def test_find(self):
        """测试查找"""
        self.lst.append(5)
        self.lst.append(10)
        self.assertTrue(self.lst.find(5))
        self.assertTrue(self.lst.find(10))
        self.assertFalse(self.lst.find(99))

    def test_iter_and_foreach(self):
        """测试遍历"""
        data = [1, 2, 3]
        for x in data:
            self.lst.append(x)

        # 测试 __iter__
        collected = []
        for item in self.lst:
            collected.append(item)
        self.assertEqual(collected, data)

        # 测试 foreach
        collected2 = []
        self.lst.foreach(lambda x: collected2.append(x))
        self.assertEqual(collected2, data)

    def test_len(self):
        """测试 __len__"""
        self.assertEqual(len(self.lst), 0)
        self.lst.append(1)
        self.assertEqual(len(self.lst), 1)

    def test_index_error_insert(self):
        """测试 insert 越界"""
        with self.assertRaises(IndexError):
            self.lst.insert(-1, 1)
        with self.assertRaises(IndexError):
            self.lst.insert(1, 1)  # 空链表不能在 index=1 插入

    def test_index_error_remove(self):
        """测试 remove 越界"""
        with self.assertRaises(IndexError):
            self.lst.remove(0)  # 空链表
        self.lst.append(1)
        with self.assertRaises(IndexError):
            self.lst.remove(1)  # 越界


    def test_bool_context(self):
        """可选：如果你实现了 __bool__，可以测试；否则跳过"""
        # 当前未实现 __bool__，所以不能直接用 if lst，但 isEmpty 可用
        self.assertTrue(self.lst.isEmpty())
        self.lst.append(1)
        self.assertFalse(self.lst.isEmpty())


if __name__ == '__main__':
    unittest.main()