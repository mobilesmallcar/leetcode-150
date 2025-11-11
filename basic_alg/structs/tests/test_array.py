import unittest
from basic_alg.structs.my_Array import Array  # 假设 Array 类在 array.py 中


class TestArray(unittest.TestCase):

    def setUp(self):
        self.arr = Array()

    def test_initial_state(self):
        self.assertEqual(self.arr.size(), 0)
        self.assertTrue(self.arr.is_empty())
        self.assertEqual(str(self.arr), '[]')

    def test_append(self):
        self.arr.append(1)
        self.arr.append(2)
        self.arr.append(3)
        self.assertEqual(self.arr.size(), 3)
        self.assertEqual(str(self.arr), '[1, 2, 3]')

    def test_insert_at_beginning(self):
        self.arr.append(2)
        self.arr.append(3)
        self.arr.insert(0, 1)
        self.assertEqual(str(self.arr), '[1, 2, 3]')
        self.assertEqual(self.arr.size(), 3)

    def test_insert_at_middle(self):
        self.arr.append(1)
        self.arr.append(3)
        self.arr.insert(1, 2)
        self.assertEqual(str(self.arr), '[1, 2, 3]')

    def test_insert_at_end(self):
        self.arr.append(1)
        self.arr.append(2)
        self.arr.insert(2, 3)  # index == size
        self.assertEqual(str(self.arr), '[1, 2, 3]')

    def test_insert_out_of_range_low(self):
        with self.assertRaises(IndexError):
            self.arr.insert(-1, 1)

    def test_insert_out_of_range_high(self):
        self.arr.append(1)
        with self.assertRaises(IndexError):
            self.arr.insert(2, 2)  # size=1, valid indices: 0~1

    def test_remove_first(self):
        self.arr.append(1)
        self.arr.append(2)
        self.arr.append(3)
        self.arr.remove(0)
        self.assertEqual(str(self.arr), '[2, 3]')
        self.assertEqual(self.arr.size(), 2)

    def test_remove_middle(self):
        self.arr.append(1)
        self.arr.append(2)
        self.arr.append(3)
        self.arr.remove(1)
        self.assertEqual(str(self.arr), '[1, 3]')

    def test_remove_last(self):
        self.arr.append(1)
        self.arr.append(2)
        self.arr.remove(1)
        self.assertEqual(str(self.arr), '[1]')
        self.assertEqual(self.arr.size(), 1)

    def test_remove_empty(self):
        with self.assertRaises(IndexError):
            self.arr.remove(0)

    def test_remove_out_of_range(self):
        self.arr.append(1)
        with self.assertRaises(IndexError):
            self.arr.remove(1)

    def test_find(self):
        self.arr.append(10)
        self.arr.append(20)
        self.arr.append(30)
        self.assertEqual(self.arr.find(0), 10)
        self.assertEqual(self.arr.find(2), 30)

    def test_find_out_of_range(self):
        with self.assertRaises(IndexError):
            self.arr.find(0)
        self.arr.append(1)
        with self.assertRaises(IndexError):
            self.arr.find(1)

    def test_set(self):
        self.arr.append(1)
        self.arr.append(2)
        self.arr.set(0, 10)
        self.arr.set(1, 20)
        self.assertEqual(str(self.arr), '[10, 20]')

    def test_set_out_of_range(self):
        with self.assertRaises(IndexError):
            self.arr.set(0, 1)
        self.arr.append(1)
        with self.assertRaises(IndexError):
            self.arr.set(1, 2)

    def test_by_item_of_found(self):
        self.arr.append(10)
        self.arr.append(20)
        self.arr.append(30)
        self.assertEqual(self.arr.by_item_of(20), 1)
        self.assertEqual(self.arr.by_item_of(10), 0)
        self.assertEqual(self.arr.by_item_of(30), 2)

    def test_by_item_of_not_found(self):
        self.arr.append(1)
        self.assertEqual(self.arr.by_item_of(2), -1)
        self.assertEqual(self.arr.by_item_of(0), -1)

    def test_by_item_of_empty(self):
        self.assertEqual(self.arr.by_item_of(1), -1)

    def test_grow_capacity(self):
        # 初始容量 8，插入 9 个元素触发扩容
        for i in range(9):
            self.arr.append(i)
        self.assertEqual(self.arr.size(), 9)
        self.assertEqual(str(self.arr), '[0, 1, 2, 3, 4, 5, 6, 7, 8]')
        # 验证内部容量已翻倍（可选，需暴露 __capacity 或加 getter）
        # 此处不测内部状态，只测行为正确性

    def test_multiple_operations(self):
        self.arr.append(1)
        self.arr.insert(0, 0)
        self.arr.append(3)
        self.arr.insert(2, 2)
        self.assertEqual(str(self.arr), '[0, 1, 2, 3]')
        self.arr.remove(1)
        self.assertEqual(str(self.arr), '[0, 2, 3]')
        self.assertEqual(self.arr.by_item_of(2), 1)
        self.arr.set(1, 99)
        self.assertEqual(self.arr.find(1), 99)


if __name__ == '__main__':
    unittest.main()