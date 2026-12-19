# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if root:
            print("root.val:", root.val)
            if root.val == subRoot.val:
                if self.compare_two_nodes(root, subRoot):
                    return True
            return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)
        print("No root")
        return False

    def compare_two_nodes(self, left, right) -> bool:
            if left:
                if right:
                    if left.val != right.val:
                        return False
                    else:
                        return True and self.compare_two_nodes(left.left, right.left) and self.compare_two_nodes(left.right, right.right)
                else:
                    return False
            else:
                if right:
                    return False
                else:
                    return True