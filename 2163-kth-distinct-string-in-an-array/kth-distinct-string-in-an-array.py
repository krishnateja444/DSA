from collections import defaultdict
class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        d = defaultdict(int)
        for ch in arr:
            d[ch] += 1
        for ch in arr :
            if d[ch] == 1 :
                k -= 1
                if k == 0 :
                    return ch
        return ""
        