# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        if not preorder:
            return None

        n = len(preorder)
        inorder_pos = {val: i for i, val in enumerate(inorder)}

        root = TreeNode(preorder[0])

        # (parent, direction, lo, hi)
        # Valid inorder range is [lo, hi)
        stack = []

        root_idx = inorder_pos[root.val]

        # Push right first because stack is LIFO and preorder visits left first
        if root_idx + 1 < n:
            stack.append((root, 1, root_idx + 1, n))

        if root_idx > 0:
            stack.append((root, 0, 0, root_idx))

        for val in preorder[1:]:
            node = TreeNode(val)
            idx = inorder_pos[val]

            # Discard regions that this preorder node cannot belong to
            while True:
                parent, direction, lo, hi = stack.pop()

                if lo <= idx < hi:
                    break

            if direction == 0:
                parent.left = node
            else:
                parent.right = node

            # Split this node's region into its right and left regions.
            # Right first because left needs to be processed first.
            if idx + 1 < hi:
                stack.append((node, 1, idx + 1, hi))

            if lo < idx:
                stack.append((node, 0, lo, idx))

        return root