# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# preorder = dfs traversal, immediately print every node visited
# inorder = dfs traversal, print nodes after leftmost node has been visited

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        # Observations:
        # 1. preorder[0] = root
        # 2. inorder[0] = min/left-most node
        # 3. inorder[:index_of_root] are on the left of the root
        # 4. inorder[index_of_root+1:] are on the right of the root

        # Strategy:
        # Iterate through preorder, processing each value into a node sequentially
        # Convert in order to a value:index dictionary
        # Maintain a upper lower limit stack
        root = TreeNode(preorder[0])
        inorder_pos = {val:i for i, val in enumerate(inorder)}
        # Limit stack tuple: (previous_node, direction, lower, upper)
        # Instantiate with limits for right child, then left child
        limit_stack = [(root, "r", inorder_pos[preorder[0]],len(inorder)-1), (root, "l",0,inorder_pos[preorder[0]])]
        for i in range(1,len(preorder)):
            curr_node = TreeNode(preorder[i])
            while True:
                prev_node, direction, lower_limit, upper_limit = limit_stack.pop()
                if lower_limit <= inorder_pos[preorder[i]] <= upper_limit:
                    if direction == "l":
                        prev_node.left = curr_node
                    else:
                        prev_node.right = curr_node
                    break

            limit_stack.append((curr_node, "r", inorder_pos[curr_node.val], upper_limit))
            limit_stack.append((curr_node, "l", lower_limit, inorder_pos[curr_node.val]))
        return root