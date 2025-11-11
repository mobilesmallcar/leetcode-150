import unittest
from basic_alg.sorting.basic.bubble_sort import bubble_sort

class TestBubbleSort(unittest.TestCase):

    def test_sorted_array(self):
        self.assertEqual(bubble_sort([1, 2, 3, 4, 5]), [1, 2, 3, 4, 5])

    def test_reverse_sorted(self):
        self.assertEqual(bubble_sort([5, 4, 3, 2, 1]), [1, 2, 3, 4, 5])

    def test_random_order(self):
        self.assertEqual(bubble_sort([3, 1, 4, 1, 5, 9, 2]), [1, 1, 2, 3, 4, 5, 9])

    def test_empty_array(self):
        self.assertEqual(bubble_sort([]), [])

    def test_single_element(self):
        self.assertEqual(bubble_sort([42]), [42])

    def test_duplicates(self):
        self.assertEqual(bubble_sort([2, 2, 2]), [2, 2, 2])

if __name__ == '__main__':
    unittest.main()