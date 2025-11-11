import unittest
from basic_alg.sorting.basic.selection_sort import selection_sort

class TestSelectionSort(unittest.TestCase):

    def test_sorted_array(self):
        self.assertEqual(selection_sort([1, 2, 3]), [1, 2, 3])

    def test_reverse_sorted(self):
        self.assertEqual(selection_sort([3, 2, 1]), [1, 2, 3])

    def test_random_order(self):
        self.assertEqual(selection_sort([5, 1, 4, 2, 8]), [1, 2, 4, 5, 8])

    def test_empty(self):
        self.assertEqual(selection_sort([]), [])

    def test_single(self):
        self.assertEqual(selection_sort([7]), [7])

    def test_duplicates(self):
        self.assertEqual(selection_sort([3, 1, 3, 2]), [1, 2, 3, 3])

if __name__ == '__main__':
    unittest.main()