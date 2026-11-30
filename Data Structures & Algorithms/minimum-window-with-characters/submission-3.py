class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(t) > len(s):
            return ""

        # Required counts
        td = {}
        for c in t:
            td[c] = td.get(c, 0) + 1

        # Current window counts
        sd = {}

        left_pointer = 0
        best_left_pointer = 0
        best_right_pointer = len(s) + 1

        # Number of characters whose required frequency is currently met
        have = 0
        need = len(td)

        for right_pointer in range(len(s)):
            c = s[right_pointer]

            # Add right character to window
            if c in td:
                sd[c] = sd.get(c, 0) + 1

                # This requirement has just become satisfied
                if sd[c] == td[c]:
                    have += 1

            # Window contains everything required by t
            while have == need:
                # Record current window
                if right_pointer - left_pointer + 1 < best_right_pointer - best_left_pointer:
                    best_left_pointer = left_pointer
                    best_right_pointer = right_pointer + 1

                # Shrink from the left
                left_char = s[left_pointer]

                if left_char in td:
                    sd[left_char] -= 1

                    # Removing this character made the window invalid
                    if sd[left_char] < td[left_char]:
                        have -= 1

                left_pointer += 1

        if best_right_pointer == len(s) + 1:
            return ""

        return s[best_left_pointer:best_right_pointer]