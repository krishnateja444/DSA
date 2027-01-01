from collections import Counter
class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        """ans = set()
        counts = Counter(bulbs)
        for bulb in bulbs :
            if counts[bulb] % 2 != 0 :
                ans.add(bulb)
        ans = sorted(ans)
        return ans"""
        c = [0]*(101)
        for b in bulbs :
            c[b] += 1
        ans = []
        for i in range(1,101):
            if c[i] % 2 != 0 :
                ans.append(i)
        return ans
        