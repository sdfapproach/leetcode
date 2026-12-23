# https://leetcode.com/problems/total-appeal-of-a-string/?envType=daily-question&envId=2026-12-23
# Total Appeal of A String

class Solution:
    def appealSum(self, s: str) -> int:
        
        last = {}
        total = curr = 0

        for i, c in enumerate(s):
            curr += i - last.get(c, -1)
            last[c] = i
            total += curr

        return total