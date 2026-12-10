class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        d = {}
        for i,num in enumerate(nums):
            d[num] = i
        for old,new in operations :
            d[new] = d.pop(old)
        for num in d :
            nums[d[num]] = num
        return nums

        