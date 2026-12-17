class Solution:
    def findDegrees(self, matrix: list[list[int]]) -> list[int]:
        m = len(matrix)
        ans = [0]*(m)
        for i in range(m):
            for j in range(m):
                ans[i] += matrix[i][j]
        return ans
        