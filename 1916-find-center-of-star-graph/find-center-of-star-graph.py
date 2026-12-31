class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        n = len(edges) + 1
        adj = [-1]*(n+1)
        maxi = 0
        ans = -1
        for u,v in edges:
            adj[u] += 1
            adj[v] += 1
            if adj[u] > maxi :
                maxi = adj[u]
                ans = u
            if adj[v] > maxi :
                maxi = adj[v]
                ans = v
        return ans
        
        

        