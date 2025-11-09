import unittest
from binary_tree import BinaryTree  # 假设你的 BinaryTree 类在 binary_tree.py 中


class TestBinaryTree(unittest.TestCase):
    def test_empty_tree(self):
        """测试空树"""
        bt = BinaryTree()
        self.assertEqual(bt.to_list(), [])
        self.assertEqual(bt.inorder(), [])
        self.assertEqual(bt.preorder(), [])
        self.assertEqual(bt.postorder(), [])
        self.assertEqual(bt.level_order(), [])

    def test_single_node(self):
        """测试单节点树"""
        bt = BinaryTree.from_list([1])
        self.assertEqual(bt.to_list(), [1])
        self.assertEqual(bt.inorder(), [1])
        self.assertEqual(bt.preorder(), [1])
        self.assertEqual(bt.postorder(), [1])
        self.assertEqual(bt.level_order(), [[1]])

    def test_complete_binary_tree(self):
        """测试完全二叉树 [1,2,3,4,5,6,7]"""
        arr = [1, 2, 3, 4, 5, 6, 7]
        bt = BinaryTree.from_list(arr)
        self.assertEqual(bt.to_list(), arr)
        self.assertEqual(bt.inorder(), [4, 2, 5, 1, 6, 3, 7])
        self.assertEqual(bt.preorder(), [1, 2, 4, 5, 3, 6, 7])
        self.assertEqual(bt.postorder(), [4, 5, 2, 6, 7, 3, 1])
        self.assertEqual(bt.level_order(), [[1], [2, 3], [4, 5, 6, 7]])

    def test_incomplete_tree(self):
        """测试非完全二叉树 [1,2,3,None,4,5]"""
        arr = [1, 2, 3, None, 4, 5]
        bt = BinaryTree.from_list(arr)
        self.assertEqual(bt.to_list(), arr)
        self.assertEqual(bt.inorder(), [2, 4, 1, 5, 3])
        self.assertEqual(bt.preorder(), [1, 2, 4, 3, 5])
        self.assertEqual(bt.postorder(), [4, 2, 5, 3, 1])
        self.assertEqual(bt.level_order(), [[1], [2, 3], [4, 5]])

    def test_tree_with_null_root(self):
        """测试根节点为 None 的情况"""
        bt = BinaryTree.from_list([None])
        self.assertIsNone(bt.root)
        self.assertEqual(bt.to_list(), [])

    def test_tree_with_trailing_nulls(self):
        """测试末尾带 None 的序列（应被自动截断）"""
        # 输入带末尾 None，但 to_list 应移除它们
        bt = BinaryTree.from_list([1, 2, None, 3, None, None, None])
        # 验证重建后的序列已清理末尾 None
        self.assertEqual(bt.to_list(), [1, 2, None, 3])

    def test_level_order_empty_tree(self):
        """显式测试层序遍历空树"""
        bt = BinaryTree()
        self.assertEqual(bt.level_order(), [])

    def test_traversal_consistency(self):
        """验证遍历结果的一致性（通过重建验证）"""
        original = [3, 9, 20, None, None, 15, 7]
        bt = BinaryTree.from_list(original)

        # 验证序列化/反序列化一致性
        reconstructed = bt.to_list()
        self.assertEqual(original, reconstructed)

        # 验证层序遍历结构
        self.assertEqual(bt.level_order(), [[3], [9, 20], [15, 7]])


if __name__ == '__main__':
    unittest.main()