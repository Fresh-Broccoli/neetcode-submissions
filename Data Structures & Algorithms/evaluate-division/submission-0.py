class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:
        # Maintain a dictionary in a dictionary
        # where:
        # the outer key = source node
        # inner key = destination node
        # inner value = respective values
        # eg for example 1: {"a":{"b":4},"b":{"c":1,"a":1/4}, ...}
        
        # First, create that dictionary:
        # Complexity: O(E)
        source_to_destination_dict = {}
        for i in range(len(equations)):
            # lst is guaranteed to have 2 elements, source and destination respectively
            a, b = equations[i]
            if a in source_to_destination_dict:
                source_to_destination_dict[a][b] = values[i]
            else:
                source_to_destination_dict[a] = {b:values[i]}
            # Update the inverse too:
            if b in source_to_destination_dict:
                source_to_destination_dict[b][a] = 1/values[i]
            else:
                source_to_destination_dict[b] = {a:1/values[i]}
        
        # Define a helper function that does BFS while outputting a list of traversed nodes
        from collections import deque

        def bfs(graph, start, target):
            if start not in graph or target not in graph:
                return -1

            queue = deque([(start, 1.0)])
            visited = {start}

            while queue:
                node, product = queue.popleft()

                if node == target:
                    return product

                for neighbor, weight in graph[node].items():
                    if neighbor not in visited:
                        visited.add(neighbor)
                        queue.append((neighbor, product * weight))

            return -1


        # Iterate through queries
        return [bfs(source_to_destination_dict, query[0], query[1]) for query in queries]