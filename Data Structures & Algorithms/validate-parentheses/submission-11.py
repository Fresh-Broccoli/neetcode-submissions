class Solution:
    def isValid(self, s: str) -> bool:
        left = ["(", "{", "["]
        right = [")", "}", "]"]
        right_to_left = {right[i]:left[i] for i in range(len(left))}
        stack = []
        for symbol in s:
            if symbol in right_to_left and len(stack) > 0:
                if right_to_left[symbol] == stack[-1]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(symbol)
        return len(stack) == 0
