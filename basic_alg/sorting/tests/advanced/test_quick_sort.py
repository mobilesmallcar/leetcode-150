import unittest
from basic_alg.sorting.advanced.quick_sort import quick_sort

class TestQuickSort(unittest.TestCase):

    def test_random_input(self):
        self.assertEqual(quick_sort([3, 6, 8, 10, 1, 2, 1]), [1, 1, 2, 3, 6, 8, 10])

    def test_sorted(self):
        self.assertEqual(quick_sort([1, 2, 3]), [1, 2, 3])

    def test_reverse(self):
        self.assertEqual(quick_sort([9, 5, 1]), [1, 5, 9])

    def test_empty(self):
        self.assertEqual(quick_sort([]), [])

    def test_single(self):
        self.assertEqual(quick_sort([10]), [10])

    def test_duplicates(self):
        self.assertEqual(quick_sort([4, 2, 4, 2, 1]), [1, 2, 2, 4, 4])

if __name__ == '__main__':
    unittest.main()