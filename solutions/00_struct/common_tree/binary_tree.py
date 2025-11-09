from collections import deque
from typing import Optional

from tree_node import TreeNode

class BinaryTree:
    def __init__(self,root: Optional[TreeNode] = None):
        self.root = root

    @classmethod
    def from_list(cls,arr):
        root = TreeNode.from_list(arr)
        return cls(root)

    def to_list(self):
        if not self.root:
            return []
        return self.root.to_list()

    def inorder(self):
        res = []
        def dfs(node):
            if node:
                dfs(node.left)
                res.append(node.val)
                dfs(node.right)
        dfs(self.root)
        return res

    def preorder(self):
        res = []
        def dfs(node):
            if node:
                res.append(node.val)
                dfs(node.left)
                dfs(node.right)
        dfs(self.root)
        return res

    def postorder(self):
        res = []
        def dfs(node):
            if node:
                dfs(node.left)
                dfs(node.right)
                res.append(node.val)

        dfs(self.root)
        return res

    def level_order(self):
        if not self.root:
            return []
        res = []
        q = deque([self.root])
        while q:
            level = []
            for _ in range(len(q)):
                node = q.popleft()
                level.append(node.val)
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
            res.append(level)
        return res



