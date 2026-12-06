from collections import defaultdict
class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        d = defaultdict(list)
        indegrees,outdegrees = defaultdict(int),defaultdict(int)
        for a,b in pairs :
            d[a].append(b)
            indegrees[b] += 1
            outdegrees[a] += 1
        startnode = -1
        for node in outdegrees :
            if outdegrees[node] == indegrees[node] + 1 :
                startnode = node
                break
        if startnode == - 1 :
            startnode = pairs[0][0]
        stack = [startnode]
        ans = []
        while stack:
            node = stack[-1]
            if d[node] :
                stack.append(d[node].pop())
            else :
                ans.append(node)
                stack.pop()
        ans.reverse()
        return [[ans[i-1],ans[i]] for i in range(1,len(ans))]
       

        