class Solution:
    def minLights(self, lights):
        n = len(lights)

        diff = [0] * (n + 1)

        # Mark coverage of existing bulbs
        for i in range(n):
            if lights[i] > 0:
                v = lights[i]
                l = max(0, i - v)
                r = min(n - 1, i + v)

                diff[l] += 1
                diff[r + 1] -= 1

        visible = [0] * n
        cur = 0

        for i in range(n):
            cur += diff[i]
            visible[i] = 1 if cur > 0 else 0

        ans = 0
        i = 0

        while i < n:
            if visible[i]:
                i += 1
                continue

            length = 0
            while i < n and not visible[i]:
                length += 1
                i += 1

            ans += (length + 2) // 3  # ceil(length / 3)

        return ans