# https://leetcode.com/problems/subsequence-after-one-replacement/?envType=daily-question&envId=2026-12-11
# Subsequence After One Replacement

class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        
        m = len(s)

        if m > len(t):
            return False

        p0 = p1 = 0

        for c in t:
            if p1 < m and s[p1] == c:
                p1 += 1

            p1 = max(p1, p0 + 1)

            if p0 < m and s[p0] == c:
                p0 += 1

            if p1 >= m:
                return True

        return p1 >= m