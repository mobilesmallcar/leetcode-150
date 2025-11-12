# bst.py
from collections import deque
from typing import Optional, Any, List, Callable


class TreeNode:
    """BST 节点定义"""

    def __init__(self, val: Any = 0, left: Optional['TreeNode'] = None, right: Optional['TreeNode'] = None):
        self.val = val
        self.left = left
        self.right = right

    def __repr__(self) -> str:
        return f"TreeNode({self.val})"


class BinarySearchTree:
    """二叉搜索树类"""

    def __init__(self):
        self.root: Optional[TreeNode] = None
        self.size = 0

    def is_empty(self):
        return self.size == 0

    def insert(self, val: Any) -> None:
        # 如果这个值已经存在
        if self.search(val):
            return
        """插入一个值"""
        self.root = self._insert(self.root, val)
        self.size += 1

    def _insert(self, node: Optional[TreeNode], val: Any) -> TreeNode:

        if node is None:
            return TreeNode(val)
        if val < node.val:
            node.left = self._insert(node.left, val)
        else:  # val > node.val
            node.right = self._insert(node.right, val)
        return node

    def search(self, val: Any) -> bool:
        """查找一个值是否存在"""
        return self._search(self.root, val)

    def _search(self, node: Optional[TreeNode], val: Any) -> bool:
        # 迭代版本
        # while node:
        #     if node.val == val:
        #         return True
        #     node = node.left if val < node.val else node.right
        # return False
        # 递归版本
        if node is None:
            return False
        if node.val == val:
            return True
        return self._search(node.left, val) if val < node.val else self._search(node.right, val)

    def delete(self, val: Any) -> None:
        # 未查到
        if not self.search(val):
            return
        """删除一个值"""
        self.root = self._delete(self.root, val)
        self.size -= 1

    def _delete(self, node: Optional[TreeNode], val: Any) -> Optional[TreeNode]:
        if node is None:
            return None
        if val < node.val:
            node.left = self._delete(node.left, val)
        elif val > node.val:
            node.right = self._delete(node.right, val)
        else:
            # first -校验是否是子节点
            if node.left is None:
                return node.right
            elif node.right is None:
                return node.left
            else:
                successor = node.right
                while successor.left:
                    successor = successor.left
                node.val = successor.val
                node.right = self._delete(node.right, successor.val)
        return node

    def inorder(self) -> list:
        """中序遍历（用于验证 BST 性质）"""
        result = []

        def dfs(node: Optional[TreeNode], result: list) -> None:
            if node:
                dfs(node.left, result)
                result.append(node.val)
                dfs(node.right, result)

        dfs(self.root, result)
        return result

    def preorder(self) -> list:
        """前序遍历（用于验证 BST 性质）"""
        result = []

        def dfs(node: Optional[TreeNode], result: list) -> None:
            if node:
                result.append(node.val)
                dfs(node.left, result)
                dfs(node.right, result)

        dfs(self.root, result)
        return result

    def postorder(self) -> list:
        """后序遍历（用于验证 BST 性质）"""
        result = []

        def dfs(node: Optional[TreeNode], result: list) -> None:
            if node:
                dfs(node.left, result)
                dfs(node.right, result)
                result.append(node.val)

        dfs(self.root, result)
        return result

    def level_order(self) -> List[List[Any]]:
        if not self.root:
            return []
        result = []
        queue = deque([self.root])
        while queue:
            # level = []
            for _ in range(len(queue)):
                node = queue.popleft()
                result.append(node.val)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            # result.append(level)
        return result

    def __repr__(self) -> str:
        """便于调试的树结构表示（可选：可打印层级结构）"""
        return f"BST({self.inorder()})"

    def for_each(self, func: Callable[[int], None], order: str = "inorder") -> None:
        if order == "inorder":
            traversal = self.inorder()
        elif order == "preorder":
            traversal = self.preorder()
        elif order == "postorder":
            traversal = self.postorder()
        elif order == "levelorder":
            traversal = self.level_order()
        else:
            raise ValueError(f"Unsupported order: {order}")
        for val in traversal:
            func(val)