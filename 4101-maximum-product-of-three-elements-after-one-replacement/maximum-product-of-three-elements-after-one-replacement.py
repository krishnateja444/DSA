class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        maxi = float('-inf')
        maxijr = float('-inf')
        for num in nums :
            if abs(num) > maxi :
                maxijr = maxi
                maxi = abs(num)
            elif abs(num) > maxijr :
                maxijr = abs(num)
        return maxi*maxijr*(10**5)
        