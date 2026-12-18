# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        
        def compare_two_nodes(left, right) -> bool:
            if left:
                if right:
                    if left.val != right.val:
                        return False
                    else:
                        return True and compare_two_nodes(left.left, right.left) and compare_two_nodes(left.right, right.right)
                else:
                    return False
            else:
                if right:
                    return False
                else:
                    return True
        return compare_two_nodes(p, q)