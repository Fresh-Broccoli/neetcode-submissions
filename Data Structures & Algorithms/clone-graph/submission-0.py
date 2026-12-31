class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        clones = {}

        def clone(node):
            if node in clones:
                return clones[node]

            copy = Node(node.val)
            clones[node] = copy

            copy.neighbors = [clone(n) for n in node.neighbors]

            return copy

        return clone(node) if node else None