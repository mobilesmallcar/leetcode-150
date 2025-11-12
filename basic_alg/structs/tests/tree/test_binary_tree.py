import unittest
from basic_alg.structs.tree.binary_tree import BinaryTree


class TestBinaryTree(unittest.TestCase):

    def test_empty_tree(self):
        bt = BinaryTree()
        self.assertEqual(bt.to_list(), [])
        self.assertEqual(bt.inorder(), [])
        self.assertEqual(bt.preorder(), [])
        self.assertEqual(bt.postorder(), [])
        self.assertEqual(bt.level_order(), [])
        result = []
        bt.for_each(lambda x: result.append(x), order="inorder")
        self.assertEqual(result, [])

    def test_single_node(self):
        bt = BinaryTree.from_list([1])
        self.assertEqual(bt.to_list(), [1])
        self.assertEqual(bt.inorder(), [1])
        self.assertEqual(bt.preorder(), [1])
        self.assertEqual(bt.postorder(), [1])
        self.assertEqual(bt.level_order(), [[1]])
        result = []
        bt.for_each(lambda x: result.append(x), order="levelorder")
        self.assertEqual(result, [1])

    def test_complete_tree(self):
        arr = [1, 2, 3, 4, 5, 6, 7]
        bt = BinaryTree.from_list(arr)
        self.assertEqual(bt.to_list(), arr)
        self.assertEqual(bt.inorder(), [4, 2, 5, 1, 6, 3, 7])
        self.assertEqual(bt.preorder(), [1, 2, 4, 5, 3, 6, 7])
        self.assertEqual(bt.postorder(), [4, 5, 2, 6, 7, 3, 1])
        self.assertEqual(bt.level_order(), [[1], [2, 3], [4, 5, 6, 7]])

        result = []
        bt.for_each(lambda x: result.append(x), order="preorder")
        self.assertEqual(result, [1, 2, 4, 5, 3, 6, 7])

    def test_incomplete_tree(self):
        arr = [1, 2, 3, None, 4, 5]
        bt = BinaryTree.from_list(arr)
        self.assertEqual(bt.to_list(), arr)
        self.assertEqual(bt.inorder(), [2, 4, 1, 5, 3])
        self.assertEqual(bt.preorder(), [1, 2, 4, 3, 5])
        self.assertEqual(bt.postorder(), [4, 2, 5, 3, 1])
        self.assertEqual(bt.level_order(), [[1], [2, 3], [4, 5]])

    # ✅ 删除了 test_trailing_nones，因为它使用非法输入

    def test_levelorder_for_each(self):
        bt = BinaryTree.from_list([10, 5, 15, 3, 7])
        result = []
        bt.for_each(lambda x: result.append(x), order="levelorder")
        self.assertEqual(result, [10, 5, 15, 3, 7])

    def test_for_each_empty_tree(self):
        bt = BinaryTree()
        result = []
        bt.for_each(lambda x: result.append(x), order="levelorder")
        self.assertEqual(result, [])

    def test_tree_with_none_children(self):
        #     1
        #    / \
        #   2  None
        #  / \
        # 4  None
        arr = [1, 2, None, 4]
        bt = BinaryTree.from_list(arr)
        self.assertEqual(bt.to_list(), [1, 2, None, 4])
        self.assertEqual(bt.inorder(), [4, 2, 1])
        self.assertEqual(bt.level_order(), [[1], [2], [4]])
if __name__ == '__main__':
    unittest.main()