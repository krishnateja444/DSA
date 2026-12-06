from collections import defaultdict
class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        par = [i for i in range(len(s))]
        def find_par(node):
            if node == par[node] :
                return node
            par[node] = find_par(par[node])
            return par[node]
        def union(a,b):
            px = find_par(a)
            py = find_par(b)
            if px != py :
                par[px] = py
        for a,b in pairs :
            union(a,b)
        groups = defaultdict(list)
        for i in range(len(s)):
            root = find_par(i)
            groups[root].append(i)
        res = ['a']*(len(s))
        for group in groups.values() :
            chars = sorted(s[i] for i in group)
            group.sort()
            for i,ch in zip(group,chars):
                res[i] = ch
        return ''.join(res)
        