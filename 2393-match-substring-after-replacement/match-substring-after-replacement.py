from collections import defaultdict
class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        s = list(s)
        n = len(s)
        """def check_sub(l):
            m = len(l)
            i,j = 0,0
            while i < n and j < m :
                if s[i] == l[j] :
                    i += 1
                    j += 1
                else :
                    i = i - j + 1
                    j = 0
            return j == m"""
        d = defaultdict(list)
        for o,new in mappings :
            d[o].append(new)
        m = len(sub)
        i,j = 0,0
    
        while i < n and j < m :
            if s[i] == sub[j] :
                i += 1
                j += 1
                
            elif sub[j] in d :
                if s[i] in d[sub[j]] :
                    i += 1
                    j += 1
                else :
                    i = i - j + 1
                    j = 0
            else :
                i = i - j + 1
                j = 0
        return j == m
        
            
        
            

        