# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        def count_depth(node: Optional[TreeNode]) -> int:
            if not node:
                return 0
            return 1 + max(count_depth(node.left), count_depth(node.right))
        return count_depth(root)