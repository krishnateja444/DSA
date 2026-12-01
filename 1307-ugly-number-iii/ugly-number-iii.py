class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        import math
        low = 1
        high = min(a,b,c)*(n)
        def count(x):
            return x//a + x//b + x//c - x//math.lcm(a,b) -  x//math.lcm(c,b) - x//math.lcm(a,c) + x//math.lcm(a,b,c)

        while low < high :
            mid = (low + high)//2
            if count(mid) >= n :
                high = mid 
            else :
                low = mid + 1
        return high
            



        