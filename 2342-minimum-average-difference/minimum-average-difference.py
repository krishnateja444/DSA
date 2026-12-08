class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        ans = -1
        n = len(nums)
        tot = sum(nums)
        mini = float('inf')
        curr = 0
        for i,num in enumerate(nums):
            curr += num
            tot -= num
            if n-i-1 == 0 :
                val = curr//(i+1)
            else :
                val = abs(curr//(i+1) - (tot)//(n-i-1))
            if val < mini :
                mini = val
                ans = i
        return ans
        