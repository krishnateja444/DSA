
class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)

        if n <= 2:
            return n

        diff = [nums[i+1] - nums[i] for i in range(n-1)]
        m = n - 1

        # left[i]: consecutive equal differences ending at i
        left = [1] * m

        for i in range(1, m):
            if diff[i] == diff[i-1]:
                left[i] = left[i-1] + 1

        # right[i]: consecutive equal differences starting at i
        right = [1] * m

        for i in range(m-2, -1, -1):
            if diff[i] == diff[i+1]:
                right[i] = right[i+1] + 1

        # Case 1: No replacement
        ans = max(left) + 1

        # Case 2: Replace one element
        for i in range(n):

            # Equal-difference edges on either side
            L = left[i-2] if i >= 2 else 0
            R = right[i+1] if i+1 < m else 0

            # Replace using only the left or right side
            ans = max(ans, L+2, R+2)

            # Try connecting both sides
            if 0 < i < n-1:
                total = nums[i+1] - nums[i-1]

                # Replacement must be an integer
                if total % 2 == 0:
                    d = total // 2

                    l = L if i >= 2 and diff[i-2] == d else 0
                    r = R if i+1 < m and diff[i+1] == d else 0

                    ans = max(ans, l+r+3)

        return ans
