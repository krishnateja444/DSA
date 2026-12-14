class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        m = len(grid)
        n = len(grid[0])
        def check_pyr(grid):
            dp = [row[:] for row in grid]
            ans = 0
            for r in range(m-2,-1,-1):
                for c in range(1,n-1):
                    if dp[r][c] == 1 :
                        dp[r][c] = 1 + min(dp[r+1][c-1],dp[r+1][c],dp[r+1][c+1])
                        ans += (dp[r][c] - 1)
            return ans
        return check_pyr(grid) + check_pyr(grid[::-1])


        """def check_pyr(r,c):
            h = 1
            while r + h - 1 < m and c - (h - 1) >= 0 and c + (h - 1) < n :
                i = r + h - 1
                for j in range(c - (i - r),c + (i - r) + 1):
                    if grid[i][j] != 1 :
                        return max(0,h-2)
                h += 1
            return max(0,h-2)
        def check_inv_pyr(r,c):
            h = 1
            while r - h + 1 >= 0 and c - h + 1 >= 0 and c + h - 1 < n :
                i = r - h + 1
                for j in range(c - (r-i),c + (r-i)+1):
                    if grid[i][j] != 1 :
                        return max(0,h-2)
                h += 1
            return max(0,h-2)
        ans = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1 :
                    ans += (check_pyr(i,j) + check_inv_pyr(i,j))
        return ans
"""

            
        