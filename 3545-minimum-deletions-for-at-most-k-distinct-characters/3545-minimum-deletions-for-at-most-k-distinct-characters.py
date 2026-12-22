from collections import Counter

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        # Count the frequency of each character in the string
        char_frequencies = Counter(s)
      
        # Get all frequency values and sort them in ascending order
        sorted_frequencies = sorted(char_frequencies.values())
      
        # Calculate minimum deletions needed to keep only k distinct characters
        # Sum all frequencies except the k largest ones (which we want to keep)
        # If k >= number of distinct characters, no deletions needed (sum of empty list is 0)
        min_deletions = sum(sorted_frequencies[:-k] if k > 0 else sorted_frequencies)
      
        return min_deletions
