from collections import deque
class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        ans = []
        m = len(land)
        n = len(land[0])
        visited = [[False]*(n) for _ in range(m)]
        q = deque()
        for i in range(m):
            for j in range(n):
                if not visited[i][j] and land[i][j] == 1 :
                    q.append((i,j))
                    min_r = max_r = i
                    min_c = max_c = j
                    while q:
                        r, c = q.popleft()
                        min_r = min(min_r,r)
                        min_c = min(min_c,c)
                        max_r = max(max_r,r)
                        max_c = max(max_c,c)
                        if r > 0 and not visited[r - 1][c] and land[r - 1][c] == 1:
                            visited[r - 1][c] = True
                            q.append((r - 1, c))
                        if c > 0 and not visited[r][c - 1] and land[r][c - 1] == 1:
                            visited[r][c - 1] = True
                            q.append((r, c - 1))
                        if r + 1 < m and not visited[r + 1][c] and land[r + 1][c] == 1:
                            visited[r + 1][c] = True
                            q.append((r + 1, c))
                        if c + 1 < n and not visited[r][c + 1] and land[r][c + 1] == 1:
                            visited[r][c + 1] = True
                            q.append((r, c + 1))
                    ans.append([min_r,min_c,max_r,max_c])
        return ans

        