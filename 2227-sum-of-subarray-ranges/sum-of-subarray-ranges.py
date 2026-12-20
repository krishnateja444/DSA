class Solution:
    def subArrayRanges(self, nums: List[int]) -> int:
        ans = 0
        for i in range(len(nums)):
            mini = nums[i]
            maxi = nums[i]
            for j in range(i,len(nums)):
                mini = min(mini,nums[j])
                maxi = max(maxi,nums[j])
                ans += maxi - mini
        return ans

    """def NGE(self,l):
        ans = [len(l)]*(len(l))
        stack = []
        for i in range(len(l)-1,-1,-1):
            while stack and l[stack[-1]] <= l[i] :
                stack.pop()
            if stack :
                ans[i] = stack[-1]
            stack.append(i)
        return ans
    def PGE(self,l):
        ans = [-1]*(len(l))
        stack = []
        for i in range(len(l)):
            while stack and l[stack[-1]] < l[i] :
                stack.pop()
            if stack :
                ans[i] = stack[-1]
            stack.append(i)
        return ans
    def NSE(self,l):
        ans = [len(l)]*(len(l))
        stack = []
        for i in range(len(l)-1,-1,-1):
            while stack and l[stack[-1]] >= l[i] :
                stack.pop()
            if stack :
                ans[i] = stack[-1]
            stack.append(i)
        return ans
    def PSE(self,l):
        ans = [-1]*(len(l))
        stack = []
        for i in range(len(l)):
            while stack and l[stack[-1]] > l[i] :
                stack.pop()
            if stack :
                ans[i] = stack[-1]
            stack.append(i)
        return ans

    def subArrayRanges(self, nums: List[int]) -> int:
        total_max = 0
        total_min = 0
        n = len(nums)
        nge = self.NGE(nums)
        nse = self.NSE(nums)
        pse = self.PSE(nums)
        pge = self.PGE(nums)
        for i in range(len(nums)):
            mr = nge[i] - i
            ml = i - pge[i] 
            total_max += nums[i]*(ml)*(mr)
            nl = i - pse[i]
            nr = nse[i] - i
            total_min += nums[i]*(nl)*(nr)
        return total_max - total_min"""
        