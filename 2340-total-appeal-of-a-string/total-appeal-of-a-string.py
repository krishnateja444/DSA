class Solution:
    def appealSum(self, s: str) -> int:
        if len(s) == len(set(s)):
            ans = 0
            for x in range(len(s)):
                ans += (len(s) - x)*(x + 1)
            return ans
        prev = [-1]*(len(s))
        d = {}
        for i in range(len(s)) :
            if s[i] not in d :
                d[s[i]] = i
            else :
                prev[i] = d[s[i]]
                d[s[i]] = i
        ans = 0
        for i in range(len(s)):
            ans += (i-prev[i])*(len(s)-i)
        return ans


        

        
        