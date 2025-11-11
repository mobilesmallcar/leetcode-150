from collections import deque
from typing import Optional, List, Callable

from .tree_node import TreeNode


class BinaryTree:
    def __init__(self, root: Optional[TreeNode] = None):
        self.root = root

    @classmethod
    def from_list(cls, arr: List[Optional[int]]) -> "BinaryTree":
        # return TreeNode.from_list(arr)
        root = TreeNode.from_list(arr)
        return cls(root)

    def to_list(self) -> List[Optional[int]]:
        # root = TreeNode(self.root)
        # return root.to_list()
        if self.root is None:
            return []
        return self.root.to_list()

    def inorder(self) -> List[int]:
        res = []
        # def dfs(node):
        #     if node:
        #         dfs(node.left)
        #         res.append(node.val)
        #         dfs(node.right)
        # dfs(self.root)
        self._dfs(self.root,"inorder",res)
        return res

    def preorder(self) -> List[int]:
        res = []
        # def dfs(node):
        #     if node:
        #         res.append(node.val)
        #         dfs(node.left)
        #         dfs(node.right)
        # dfs(self.root)
        self._dfs(self.root, "preorder", res)
        return res

    def postorder(self) -> List[int]:
        res = []
        # def dfs(node):
        #     if node:
        #         dfs(node.left)
        #         dfs(node.right)
        #         res.append(node.val)
        #
        # dfs(self.root)
        self._dfs(self.root, "postorder", res)
        return res

    def level_order(self) -> List[List[int]]:
        if not self.root:
            return []
        res = []
        queue = deque([self.root])
        while queue:
            level = []
            for _ in range(len(queue)):
                node = queue.popleft()
                level.append(node.val)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
                # node = queue.popleft()
                # if node:
                #     level.append(node.val)
                #     queue.append(node.left)
                #     queue.append(node.right)
            res.append(level)
        return res

    # def for_each(self, func: Callable[[int], None], order: str = "inorder") -> None:
    #     pass

    def for_each(self, func: Callable[[int], None], order: str = "inorder") -> None:
        if order == "levelorder":
            if not self.root:
                return
            q = deque([self.root])
            while q:
                node = q.popleft()
                func(node.val)
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
        else:
            # 为了复用，这里重新遍历（实际可优化，但清晰优先）
            if order == "inorder":
                res = self.inorder()
            elif order == "preorder":
                res = self.preorder()
            elif order == "postorder":
                res = self.postorder()
            else:
                raise ValueError(f"Unsupported order: {order}")
            for val in res:
                func(val)

    def _dfs(self, node, order, res):
        if not node:
            return
        if order == "preorder":
            res.append(node.val)
            self._dfs(node.left, order, res)
            self._dfs(node.right, order, res)
        elif order == "inorder":
            self._dfs(node.left, order, res)
            res.append(node.val)
            self._dfs(node.right, order, res)
        elif order == "postorder":
            self._dfs(node.left, order, res)
            self._dfs(node.right, order, res)
            res.append(node.val)
