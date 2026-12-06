class Solution:
    def resultingString(self, s: str) -> str:
        res = [s[0]]
        for i in range(1,len(s)):
            if res and ((res[-1] == 'z' and s[i] == 'a') or (res[-1] == 'a' and s[i] == 'z')):
                res.pop()
            elif res and abs(ord(res[-1]) - ord(s[i])) == 1 :
                res.pop()
            else :
                res.append(s[i])
        return "".join(res)


        