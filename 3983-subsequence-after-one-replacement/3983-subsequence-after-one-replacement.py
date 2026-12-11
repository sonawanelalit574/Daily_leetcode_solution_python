class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False
        
        def find_next(start: int, target: str) -> int:
            idx = start + 1
            while idx < m and t[idx] != target:
                idx += 1
            return idx

        a = -1  # Earliest end index in t using 0 replacements
        b = -1  # Earliest end index in t using <= 1 replacement

        for ch in s:
            # Update b before a so we use the previous iteration's 'a'
            next_b_no_replace = find_next(b, ch) if b < m else m
            next_b_with_replace = a + 1 if a < m else m
            b = min(next_b_no_replace, next_b_with_replace)

            # Update a (must match ch strictly)
            a = find_next(a, ch) if a < m else m

            if b >= m:
                return False

        return True
