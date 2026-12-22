class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        d = {}
        for ch in s :
            if ch not in d :
                d[ch] = 1
            else :
                d[ch] += 1
        l = sorted(d.items(), key = lambda item:item[1])
        ans = 0
        for i in range(len(d)-k):
            ans += l[i][1]
        return ans

        