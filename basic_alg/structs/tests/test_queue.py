import unittest
from basic_alg.structs.my_queue import Queue  # 假设 Queue 类在 queue.py 中


class TestQueue(unittest.TestCase):

    def setUp(self):
        self.q = Queue()

    def test_initial_state(self):
        self.assertEqual(self.q.size, 0)
        self.assertTrue(self.q.is_empty())

    def test_push_single(self):
        self.q.push(10)
        self.assertEqual(self.q.size, 1)
        self.assertFalse(self.q.is_empty())
        self.assertEqual(self.q.peek(), 10)

    def test_push_multiple(self):
        self.q.push(1)
        self.q.push(2)
        self.q.push(3)
        self.assertEqual(self.q.size, 3)
        self.assertEqual(self.q.peek(), 1)  # 队首不变

    def test_pop_single(self):
        self.q.push(100)
        data = self.q.pop()
        self.assertEqual(data, 100)
        self.assertEqual(self.q.size, 0)
        self.assertTrue(self.q.is_empty())

    def test_pop_multiple(self):
        self.q.push(1)
        self.q.push(2)
        self.q.push(3)
        self.assertEqual(self.q.pop(), 1)
        self.assertEqual(self.q.pop(), 2)
        self.assertEqual(self.q.pop(), 3)
        self.assertTrue(self.q.is_empty())

    def test_peek(self):
        self.q.push(42)
        self.q.push(84)
        self.assertEqual(self.q.peek(), 42)  # 不改变队列
        self.assertEqual(self.q.size, 2)

    def test_pop_empty(self):
        with self.assertRaises(Exception) as context:
            self.q.pop()
        self.assertIn("队列为空", str(context.exception))

    def test_peek_empty(self):
        with self.assertRaises(Exception) as context:
            self.q.peek()
        self.assertIn("队列为空", str(context.exception))

    def test_mixed_operations(self):
        self.q.push(10)
        self.q.push(20)
        self.assertEqual(self.q.pop(), 10)
        self.q.push(30)
        self.assertEqual(self.q.peek(), 20)
        self.assertEqual(self.q.pop(), 20)
        self.assertEqual(self.q.pop(), 30)
        self.assertTrue(self.q.is_empty())

    def test_size_updates_correctly(self):
        self.assertEqual(self.q.size, 0)
        self.q.push(1)
        self.assertEqual(self.q.size, 1)
        self.q.push(2)
        self.assertEqual(self.q.size, 2)
        self.q.pop()
        self.assertEqual(self.q.size, 1)
        self.q.pop()
        self.assertEqual(self.q.size, 0)


if __name__ == '__main__':
    unittest.main()