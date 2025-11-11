import unittest
from basic_alg.sorting.advanced.heap_sort import heap_sort

class TestHeapSort(unittest.TestCase):

    def test_random(self):
        self.assertEqual(heap_sort([12, 11, 13, 5, 6, 7]), [5, 6, 7, 11, 12, 13])

    def test_sorted(self):
        self.assertEqual(heap_sort([1, 2, 3, 4]), [1, 2, 3, 4])

    def test_reverse(self):
        self.assertEqual(heap_sort([8, 5, 3, 1]), [1, 3, 5, 8])

    def test_empty(self):
        self.assertEqual(heap_sort([]), [])

    def test_single(self):
        self.assertEqual(heap_sort([42]), [42])

    def test_duplicates(self):
        self.assertEqual(heap_sort([3, 1, 4, 1, 5, 9, 2, 6, 5]), [1, 1, 2, 3, 4, 5, 5, 6, 9])

if __name__ == '__main__':
    unittest.main()