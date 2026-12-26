# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0

        best_sum = float("-inf")

        def dfs(node: Optional[TreeNode]) -> int:
            nonlocal best_sum
            if not node:
                return 0

            # Clamp negative gains to 0 (equivalent to dropping that branch)
            left_gain = max(0, dfs(node.left))
            right_gain = max(0, dfs(node.right))

            # Best path that bends/turns at `node`
            path_through_node = node.val + left_gain + right_gain
            best_sum = max(best_sum, path_through_node)

            # Best single-branch gain to return to the parent
            return node.val + max(left_gain, right_gain)

        dfs(root)
        return best_sum
