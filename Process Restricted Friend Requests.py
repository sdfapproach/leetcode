# https://leetcode.com/problems/process-restricted-friend-requests/?envType=daily-question&envId=2026-11-29
# Process Restricted Friend Requests

class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        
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

        answer = []

        for u, v in requests:
            pu, pv = find(u), find(v)

            if pu == pv:
                answer.append(True)
                continue

            valid = True

            for x, y in restrictions:
                px, py = find(x), find(y)

                if (px == pu and py == pv) or \
                   (px == pv and py == pu):
                    valid = False
                    break

            if valid:
                union(pu, pv)

            answer.append(valid)

        return answer