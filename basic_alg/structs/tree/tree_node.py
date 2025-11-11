from collections import deque


class TreeNode:

    __slots__ = ('val','left','right')
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

    @classmethod
    def from_list(cls, arr):
        if not arr or arr[0] is None:
            return None
        root = cls(arr[0])
        queue = [root]
        i = 1
        while queue:
            node = queue.pop(0)
            if i < len(arr) and arr[i] is not None:
                node.left = cls(arr[i])
                queue.append(node.left)
            i += 1
            if i < len(arr) and arr[i] is not None:
                node.right = cls(arr[i])
                queue.append(node.right)
            i += 1
        return root

    def to_list(self):
        if not self:
            return []

        queue = deque([self])
        result = []
        while queue:
            node = queue.popleft()
            if node:
                result.append(node.val)
                queue.append(node.left)
                queue.append(node.right)
            else:
                result.append(None)
        while result and result[-1] is None:
            result.pop()
        return result
