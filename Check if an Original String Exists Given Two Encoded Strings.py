# https://leetcode.com/problems/check-if-an-original-string-exists-given-two-encoded-strings/?envType=daily-question&envId=2026-12-21
# Check if an Original String Exists Given Two Encoded Strings

class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        
        n, m = len(s1), len(s2)

        @cache
        def dfs(i, j, diff):
            if i == n and j == m:
                return diff == 0

            if diff <= 0:
                num = 0

                for k in range(i, min(i + 3, n)):
                    if not s1[k].isdigit():
                        break

                    num = num * 10 + int(s1[k])

                    if dfs(k + 1, j, diff + num):
                        return True

            if diff >= 0:
                num = 0

                for k in range(j, min(j + 3, m)):
                    if not s2[k].isdigit():
                        break

                    num = num * 10 + int(s2[k])

                    if dfs(i, k + 1, diff - num):
                        return True

            if diff > 0:
                if j < m and s2[j].isalpha():
                    return dfs(i, j + 1, diff - 1)

            elif diff < 0:
                if i < n and s1[i].isalpha():
                    return dfs(i + 1, j, diff + 1)

            elif i < n and j < m:
                if s1[i].isalpha() and s1[i] == s2[j]:
                    return dfs(i + 1, j + 1, 0)

            return False

        return dfs(0, 0, 0)