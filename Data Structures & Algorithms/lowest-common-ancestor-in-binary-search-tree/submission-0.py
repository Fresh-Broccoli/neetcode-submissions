# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right



class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        # Keep track of the nodes travelled to each both nodes
        # [5,3,1,2]
        # [5,3,4]
        # Keep popping left until the two paths diverge. The last
        # value to be popped will be the answer.
        
        # Use deque to track paths
        # deque has O(1) popleft, and O(1) append since it
        # uses a doubly linked-list under the hood
        from collections import deque

        def path_traverse(node: TreeNode, target_node: TreeNode):
            path = deque()
            while node:
                path.append(node)
                if node.val > target_node.val:
                    node = node.left
                elif node.val < target_node.val:
                    node = node.right
                else:
                    return path
            # Given that each node will exist in the tree,
            # this exception won't be reached.
            raise Exception("Node not found")
        # Complexity: 2 * O(h)
        p_path, q_path = path_traverse(root, p), path_traverse(root, q)

        # Popleft until divergence
        # Question: is it possible for p_path or q_path to be empty?
        # Answer: No, because the premise guarantees that p and q are
        # valid nodes inside the tree
        #output = p_path[0]
        while len(p_path)>0 and len(q_path)>0:
            if p_path[0].val == q_path[0].val:
                output = p_path.popleft()
                q_path.popleft()
            else:
                break
        return output