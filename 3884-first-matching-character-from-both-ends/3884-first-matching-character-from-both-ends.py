class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        # Iterate from both ends toward the middle of the string.
        # We only need to check up to the midpoint (inclusive for odd-length strings).
        for i in range(len(s) // 2 + 1):
            # Compare the character at the i-th position from the start
            # with the character at the i-th position from the end.
            if s[i] == s[-i - 1]:
                # Return the first index where the two characters match.
                return i
        # If no matching pair is found, return -1.
        return -1

class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        string_length = len(s)
        # Walk from both ends toward the center.
        for index in range(string_length // 2 + 1):
            # Character from the front vs. its mirror from the back.
            if s[index] == s[string_length - index - 1]:
                return index
        return -1
