class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)

        if n > m:
            return False

        pre = [-1] * n
        suf = [-1] * n

        j = 0
        for i in range(n):
            while j < m and s[i] != t[j]:
                j += 1

            if j == m:
                break

            pre[i] = j
            j += 1

        # Already a subsequence
        if pre[n-1] != -1:
            return True

        j = m - 1
        for i in range(n-1, -1, -1):
            while j >= 0 and s[i] != t[j]:
                j -= 1

            if j < 0:
                break

            suf[i] = j
            j -= 1

        for i in range(n):
            left = -1 if i == 0 else pre[i-1]
            right = m if i == n-1 else suf[i+1]

            if (i == 0 or pre[i-1] != -1) and \
               (i == n-1 or suf[i+1] != -1) and \
               left + 1 < right:
                return True

        return False