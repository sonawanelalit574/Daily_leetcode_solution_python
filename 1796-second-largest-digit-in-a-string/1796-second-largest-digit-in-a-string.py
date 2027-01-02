class Solution:
    def secondHighest(self, s: str) -> int:
        first = second = -1
        for c in s:
            if c.isdigit():
                d = int(c)
                if d > first:
                    first, second = d, first
                elif second < d < first:
                    second = d
        return second
