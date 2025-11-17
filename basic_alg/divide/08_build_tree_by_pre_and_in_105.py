from typing import List, Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        n = len(preorder)

        def helper(pre_left, pre_right, ino_left, ino_right):
            nonlocal inorder_enu

            if pre_left > pre_right:
                return None

            root = TreeNode(preorder[pre_left])
            root_index = inorder_enu.get(root.val)

            left_size = root_index - ino_left

            root.left = helper(pre_left + 1,
                               pre_left + left_size,
                               ino_left,
                               root_index - 1)
            root.right = helper(pre_left + left_size + 1,
                                pre_right,
                                root_index + 1,
                                ino_right)

            return root

        inorder_enu = {item: index for index, item in enumerate(inorder)}

        return helper(0, n - 1, 0, n - 1)


sol = Solution()
print(sol.buildTree([3, 9, 20, 15, 7], [9, 3, 15, 20, 7]))
