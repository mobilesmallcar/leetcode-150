import unittest
from basic_alg.sorting.basic.insertion_sort import insertion_sort

class TestInsertionSort(unittest.TestCase):

    def test_sorted(self):
        self.assertEqual(insertion_sort([1, 2, 3]), [1, 2, 3])

    def test_reverse(self):
        self.assertEqual(insertion_sort([4, 3, 2, 1]), [1, 2, 3, 4])

    def test_random(self):
        self.assertEqual(insertion_sort([6, 5, 3, 1, 8, 7, 2, 4]), [1, 2, 3, 4, 5, 6, 7, 8])

    def test_empty(self):
        self.assertEqual(insertion_sort([]), [])

    def test_one_element(self):
        self.assertEqual(insertion_sort([100]), [100])

    def test_with_duplicates(self):
        self.assertEqual(insertion_sort([2, 3, 2, 1]), [1, 2, 2, 3])

if __name__ == '__main__':
    unittest.main()