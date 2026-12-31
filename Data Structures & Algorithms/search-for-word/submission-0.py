from typing import List

class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        rows = len(board)
        cols = len(board[0])

        def dfs(row: int, col: int, seeking_index: int, visited: set) -> bool:
            # Out of bounds
            if row < 0 or row >= rows or col < 0 or col >= cols:
                return False

            # Cannot reuse a node in the current path
            if (row, col) in visited:
                return False

            # Current node must match the character we're seeking
            if board[row][col] != word[seeking_index]:
                return False

            # We matched the final character
            if seeking_index == len(word) - 1:
                return True

            # Add this node to the current path
            visited.add((row, col))

            # Search for the next character
            found = (
                dfs(row - 1, col, seeking_index + 1, visited) or
                dfs(row + 1, col, seeking_index + 1, visited) or
                dfs(row, col - 1, seeking_index + 1, visited) or
                dfs(row, col + 1, seeking_index + 1, visited)
            )

            # Backtrack: this node is no longer part of the current path
            visited.remove((row, col))

            return found

        # Every node matching word[0] can potentially start the path
        for row in range(rows):
            for col in range(cols):
                if board[row][col] == word[0]:
                    if dfs(row, col, 0, set()):
                        return True

        return False