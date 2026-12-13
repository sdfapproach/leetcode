# https://leetcode.com/problems/replace-all-digits-with-characters/?envType=daily-question&envId=2026-12-13
# Replace All Digits with Characters

class Solution:
    def replaceDigits(self, s: str) -> str:

        replaced =[]
        
        for i, c in enumerate(s):

            if i % 2 != 0:
                replaced.append(chr(ord(s[i-1]) + int(c)))
            else:
                replaced.append(c)

        return "".join(replaced)
