import unittest
from basic_alg.sorting.advanced.merge_sort import merge_sort

class TestMergeSort(unittest.TestCase):

    def test_basic(self):
        self.assertEqual(merge_sort([3, 1, 2]), [1, 2, 3])

    def test_already_sorted(self):
        self.assertEqual(merge_sort([1, 2, 3, 4]), [1, 2, 3, 4])

    def test_reverse(self):
        self.assertEqual(merge_sort([5, 4, 3, 2, 1]), [1, 2, 3, 4, 5])

    def test_empty(self):
        self.assertEqual(merge_sort([]), [])

    def test_single(self):
        self.assertEqual(merge_sort([42]), [42])

    def test_duplicates(self):
        self.assertEqual(merge_sort([5, 2, 5, 2, 1]), [1, 2, 2, 5, 5])

if __name__ == '__main__':
    unittest.main()