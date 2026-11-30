class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        """
        Observations:
        1. In the correct answer, window_size >= most_frequent_string_count + k
        """
        i = 0
        char_count = {s[0]:1}
        # Count of the most common character inside current window
        max_freq = 1
        max_len = 1
        for j in range(1,len(s)):
            # Update char_count
            # Check window size
            if s[j] in char_count:
                char_count[s[j]] += 1
            else:
                char_count[s[j]] = 1
            max_freq = max(max_freq, char_count[s[j]])

            # Check if window is valid
            # window_len = j - i + 1
            # While the number of replacements is greater than k
            # Increment i while updating char_count
            while j - i + 1 - max_freq > k:
                char_count[s[i]] -= 1
                i += 1
            max_len = max(max_len, j - i + 1)

        return max_len