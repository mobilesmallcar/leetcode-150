# test_stack.py
import unittest
from basic_alg.structs.my_stack import Stack  # 假设你的 Stack 在 my_stack.py 中


class TestStack(unittest.TestCase):

    def setUp(self):
        self.stack = Stack()

    def test_initial_state(self):
        self.assertEqual(self.stack.size, 0)
        self.assertTrue(self.stack.is_empty())

    def test_push(self):
        self.stack.push(1)
        self.stack.push(2)
        self.stack.push(3)
        self.assertEqual(self.stack.size, 3)
        self.assertFalse(self.stack.is_empty())

    def test_pop(self):
        self.stack.push(10)
        self.stack.push(20)
        self.assertEqual(self.stack.pop(), 20)
        self.assertEqual(self.stack.size, 1)
        self.assertEqual(self.stack.pop(), 10)
        self.assertEqual(self.stack.size, 0)
        self.assertTrue(self.stack.is_empty())

    def test_peek(self):
        self.stack.push("a")
        self.stack.push("b")
        self.assertEqual(self.stack.peek(), "b")  # peek 不改变栈
        self.assertEqual(self.stack.size, 2)
        self.stack.pop()
        self.assertEqual(self.stack.peek(), "a")

    def test_pop_empty(self):
        with self.assertRaises(Exception) as context:
            self.stack.pop()
        self.assertIn("栈空", str(context.exception))

    def test_peek_empty(self):
        with self.assertRaises(Exception) as context:
            self.stack.peek()
        self.assertIn("栈空", str(context.exception))

    def test_mixed_operations(self):
        self.stack.push(1)
        self.stack.push(2)
        self.assertEqual(self.stack.peek(), 2)
        self.stack.pop()
        self.stack.push(3)
        self.assertEqual(self.stack.pop(), 3)
        self.assertEqual(self.stack.pop(), 1)
        self.assertTrue(self.stack.is_empty())

    def test_size_vs_actual_list_length(self):
        # 验证你的 __size 是否和实际列表长度一致（仅适用于你当前实现）
        self.stack.push(1)
        self.stack.push(2)
        # 注意：如果你用的是私有变量 __item，这里无法直接访问
        # 所以我们只测 size 属性
        self.assertEqual(self.stack.size, 2)


if __name__ == '__main__':
    unittest.main()