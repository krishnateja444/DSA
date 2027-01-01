from collections import Counter
class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        ans = set()
        counts = Counter(bulbs)
        for bulb in bulbs :
            if counts[bulb] % 2 != 0 :
                ans.add(bulb)
        ans = sorted(ans)
        return ans
        