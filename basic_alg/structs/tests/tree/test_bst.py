import unittest
from basic_alg.structs.tree.bst import BinarySearchTree


class TestBinarySearchTree(unittest.TestCase):

    def setUp(self):
        self.bst = BinarySearchTree()

    def test_empty_tree(self):
        self.assertTrue(self.bst.is_empty())
        self.assertEqual(self.bst.size, 0)
        self.assertEqual(self.bst.inorder(), [])
        self.assertEqual(self.bst.level_order(), [])

    def test_insert_single(self):
        self.bst.insert(10)
        self.assertFalse(self.bst.is_empty())
        self.assertEqual(self.bst.size, 1)
        self.assertEqual(self.bst.inorder(), [10])

    def test_insert_duplicates(self):
        self.bst.insert(10)
        self.bst.insert(10)
        self.assertEqual(self.bst.size, 1)

    def test_search(self):
        self.bst.insert(10)
        self.bst.insert(5)
        self.bst.insert(15)
        self.assertTrue(self.bst.search(5))
        self.assertTrue(self.bst.search(15))
        self.assertFalse(self.bst.search(20))

    def test_inorder_traversal(self):
        for v in [10, 5, 15, 3, 7]:
            self.bst.insert(v)
        self.assertEqual(self.bst.inorder(), [3, 5, 7, 10, 15])

    def test_preorder_traversal(self):
        for v in [10, 5, 15, 3, 7]:
            self.bst.insert(v)
        self.assertEqual(self.bst.preorder(), [10, 5, 3, 7, 15])

    def test_postorder_traversal(self):
        for v in [10, 5, 15, 3, 7]:
            self.bst.insert(v)
        self.assertEqual(self.bst.postorder(), [3, 7, 5, 15, 10])

    def test_level_order_traversal(self):
        for v in [10, 5, 15, 3, 7]:
            self.bst.insert(v)
        self.assertEqual(self.bst.level_order(), [10, 5, 15, 3, 7])

    def test_for_each(self):
        for v in [10, 5, 15]:
            self.bst.insert(v)
        result = []
        self.bst.for_each(lambda x: result.append(x), order="levelorder")
        self.assertEqual(result, [10, 5, 15])

    def test_delete_leaf(self):
        for v in [10, 5, 15]:
            self.bst.insert(v)
        self.bst.delete(5)
        self.assertEqual(self.bst.inorder(), [10, 15])
        self.assertEqual(self.bst.size, 2)

    def test_delete_node_with_one_child(self):
        for v in [10, 5, 3]:
            self.bst.insert(v)
        self.bst.delete(5)
        self.assertEqual(self.bst.inorder(), [3, 10])

    def test_delete_node_with_two_children(self):
        for v in [10, 5, 15, 3, 7, 12]:
            self.bst.insert(v)
        self.bst.delete(5)
        # 5 被 7 替代（中序后继）
        self.assertEqual(self.bst.inorder(), [3, 7, 10, 12, 15])

    def test_delete_root(self):
        self.bst.insert(10)
        self.bst.delete(10)
        self.assertTrue(self.bst.is_empty())

    def test_for_each_empty_tree(self):
        result = []
        self.bst.for_each(lambda x: result.append(x), order="inorder")
        self.assertEqual(result, [])


if __name__ == '__main__':
    unittest.main()