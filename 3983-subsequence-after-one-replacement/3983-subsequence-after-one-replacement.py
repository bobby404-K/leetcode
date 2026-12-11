class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)

        left = [m + 1] * (n + 1)
        left[0] = 0

        for i in range(n):
            j = left[i]
            while j < m and t[j] != s[i]:
                j += 1
            if j < m:
                left[i + 1] = j + 1

        if left[n] <= m:
            return True

        right = [-1] * (n + 1)
        right[n] = m

        for i in range(n - 1, -1, -1):
            j = right[i + 1] - 1
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j >= 0:
                right[i] = j

        for i in range(n):
            if left[i] < right[i + 1]:
                return True

        return False
