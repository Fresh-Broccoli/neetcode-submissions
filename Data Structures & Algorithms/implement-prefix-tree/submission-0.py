from typing import Optional


class PrefixTree:

    def __init__(self):
        self.roots = [None for _ in range(26)]

    def insert(self, word: str) -> None:
        first_letter = word[0]
        index = ord(first_letter) - ord("a")

        if self.roots[index] is None:
            self.roots[index] = Node(first_letter)

        current_node = self.roots[index]

        # Traverse through the trie while adding letters from word
        for i in range(1, len(word)):
            current_node = current_node.get(word[i])

        # Mark this node as the end of a complete word
        current_node.is_end = True

    def search(self, word: str) -> bool:
        first_index = ord(word[0]) - ord("a")
        current_node = self.roots[first_index]

        if current_node is None:
            return False

        for i in range(1, len(word)):
            current_node = current_node.get(word[i], mode="search")

            if current_node is None:
                return False

        # The path existing isn't enough; it must be a complete word.
        return current_node.is_end

    def startsWith(self, prefix: str) -> bool:
        first_index = ord(prefix[0]) - ord("a")
        current_node = self.roots[first_index]

        if current_node is None:
            return False

        for i in range(1, len(prefix)):
            current_node = current_node.get(prefix[i], mode="search")

            if current_node is None:
                return False

        return True


class Node:
    def __init__(self, val):
        self.val = val

        # Marks whether a complete inserted word ends at this node.
        self.is_end = False

        # Each node has 26 possible children representing each
        # lower-case character in the English alphabet.
        self.children = [None for _ in range(26)]

    def get(self, val, mode="create") -> Optional["Node"]:
        index = ord(val) - ord("a")
        child = self.children[index]

        if mode == "create" and child is None:
            child = Node(val)
            self.set(child)

        return child

    def set(self, node: "Node") -> None:
        if node:
            self.children[ord(node.val) - ord("a")] = node