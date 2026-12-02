# https://leetcode.com/problems/smallest-string-with-swaps/?envType=daily-question&envId=2026-12-02
# Smallest String With Swaps

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        
        n = len(s)
        parent = list(range(n))
        size = [1] * n

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(x, y):
            x, y = find(x), find(y)

            if x == y:
                return

            if size[x] < size[y]:
                x, y = y, x

            parent[y] = x
            size[x] += size[y]

        for a, b in pairs:
            union(a, b)

        groups = defaultdict(list)

        for i in range(n):
            groups[find(i)].append(s[i])

        for chars in groups.values():
            chars.sort(reverse=True)

        return ''.join(
            groups[find(i)].pop()
            for i in range(n)
        )