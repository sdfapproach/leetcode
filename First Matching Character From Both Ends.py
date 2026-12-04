# https://leetcode.com/problems/first-matching-character-from-both-ends/?envType=daily-question&envId=2026-12-04
# First Matching Character From Both Ends

class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        
        n = len(s)

        for i, c in enumerate(s):
            if c == s[n - i - 1]:
                return i
                
        return -1