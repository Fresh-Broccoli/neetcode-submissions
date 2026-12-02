class Solution:
    def minWindow(self, s: str, t: str) -> str:
        
        # Sanity check
        if len(t) > len(s):
            return ""
        
        # Construct t dictionary where key = letter
        # and value = count
        td = {}
        for l in t:
            td[l] = td.get(l, 0) + 1
        #print("td:", td)
        # Use sliding window to keep track of shortest substring
        # left_pointer points to the left side of the window,
        # and right_pointer points to the right.
        # We will maintain a dictionary of counts for the window
        # in the same manner as td

        left_pointer, best_left_pointer, best_right_pointer = 0, 0, len(s)+1
        sd = {}

        # We will also maintain two variables have and need, which
        # represents the number of distinct keys from sd that matches
        # the count of the same key inside td, and the number of distinct
        # keys inside td respectively. This helps us keep track of whether
        # the sliding window contains a string that we can potentially output.
        have, need, found = 0, len(td), False

        for right_pointer in range(len(s)):
            # For each letter in s, check if it's inside td
            rl = s[right_pointer]
            tc = td.get(rl, 0)

            # If it's inside td, update sd by incrementing the value by 1
            if tc > 0:
                sd[rl] = sd.get(rl, 0) + 1
                if sd[rl] == tc:
                    have += 1

            # At the end of the iteration, check if have is equal to need
            # If they equal, record the best pointer values, then increment left_pointer
            while have == need:
                found = True
                #print("left_pointer:", left_pointer)
                #print("right_pointer:", right_pointer)
                #print("best_left_pointer:", best_left_pointer)
                #print("best_right_pointer:", best_right_pointer)
                #print("sd:", sd)
                if s[left_pointer] in td:
                    if right_pointer - left_pointer < best_right_pointer - best_left_pointer:
                        best_left_pointer, best_right_pointer = left_pointer, right_pointer
                    sd[s[left_pointer]] -= 1
                    if sd[s[left_pointer]] < td[s[left_pointer]]:
                        have -= 1
                left_pointer += 1


        return s[best_left_pointer:best_right_pointer+1] if found else ""

