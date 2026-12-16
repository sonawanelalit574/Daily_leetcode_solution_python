from typing import List


class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)

        # left[i]: length of the longest non-decreasing run ending at index i
        left = [1] * n
        # right[i]: length of the longest non-decreasing run starting at index i
        right = [1] * n

        # Build left runs: extend when current element is >= previous element
        for i in range(1, n):
            if nums[i] >= nums[i - 1]:
                left[i] = left[i - 1] + 1

        # Build right runs: extend when current element is <= next element
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                right[i] = right[i + 1] + 1

        # Baseline answer: the longest non-decreasing run without any removal
        ans = max(left)

        # Try removing each element nums[i] and join the runs on both sides
        for i in range(n):
            # Length of the non-decreasing run ending just before i
            prev_len = 0 if i - 1 < 0 else left[i - 1]
            # Length of the non-decreasing run starting just after i
            next_len = 0 if i + 1 >= n else right[i + 1]

            if i - 1 >= 0 and i + 1 < n and nums[i - 1] > nums[i + 1]:
                # The two neighbors cannot be joined into one run,
                # so we can only keep one side plus the removed slot
                ans = max(ans, prev_len + 1, next_len + 1)
            else:
                # The two sides can be merged after removing nums[i]
                ans = max(ans, prev_len + next_len + 1)

        return ans
