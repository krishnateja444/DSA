class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        hamsters = list(hamsters)
        ans = 0
        n = len(hamsters)
        for i in range(n):
            if hamsters[i] == 'H' :
                if (i > 0 and hamsters[i-1] ==  'F') :
                    continue
                elif (i < n - 1 and hamsters[i+1] == '.'):
                    hamsters[i+1] = 'F'
                    ans += 1
                elif (i > 0 and hamsters[i-1] == '.'):
                    hamsters[i-1] = 'F'
                    ans += 1
                else :
                    return -1
        return ans
                

