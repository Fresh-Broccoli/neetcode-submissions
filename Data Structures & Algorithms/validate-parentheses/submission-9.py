class Solution:
    def isValid(self, s: str) -> bool:
        """
        Observations:
            1. len(s) must be even
            2. Need to map left open to right close
        """

        # Mappings
        open_to_close = {"[": "]", "(": ")", "{": "}"}

        # Sanity check:
        # If len(s) is odd
        if len(s)%2 != 0:
            return False
        
        output = False
        # Keeps track of open parentheses
        mem_stack = []
        for c in s:
            # if current character is an open parenthesis,
            # append to stack
            if c in open_to_close:
                mem_stack.append(c)
            else:
                # Otherwise,
                if len(mem_stack) > 0: 
                    if c == open_to_close[mem_stack[-1]]:
                        mem_stack.pop()
                    else:
                        break
                else:
                    break
        else:
            output = len(mem_stack) == 0
        return output
