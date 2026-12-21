"""Day 21: 二叉树层序遍历 (Binary Tree Level Order Traversal)

给定二叉树根节点，按层返回每层的节点值列表。
"""

from collections import deque


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def level_order(root: TreeNode | None) -> list[list[int]]:
    if root is None:
        return []
    result: list[list[int]] = []
    queue = deque([root])
    while queue:
        level = []
        for _ in range(len(queue)):
            node = queue.popleft()
            level.append(node.val)
            if node.left is not None:
                queue.append(node.left)
            if node.right is not None:
                queue.append(node.right)
        result.append(level)
    return result


if __name__ == "__main__":
    assert level_order(None) == []
    assert level_order(TreeNode(1)) == [[1]]
    tree = TreeNode(3, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))
    assert level_order(tree) == [[3], [9, 20], [15, 7]]
    skewed = TreeNode(1, TreeNode(2, TreeNode(3)))
    assert level_order(skewed) == [[1], [2], [3]]
    print("All tests passed.")
    print(level_order(tree))
