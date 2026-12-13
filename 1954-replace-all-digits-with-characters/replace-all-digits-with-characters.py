class Solution:
    def replaceDigits(self, s: str) -> str:
        l = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']
        s = list(s)
        for i in range(1,len(s),2):
            s[i] = l[ord(s[i-1]) + int(s[i]) - ord('a')]
        return "".join(s)



        