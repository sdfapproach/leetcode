# https://leetcode.com/problems/longest-substring-without-repeating-characters/
# Longest Substring Without Repeating Characters

class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        # if len(s) == 1:
        #     return 1

        # length = 0

        # for i in range(len(s)):

        #     substr = []

        #     for j in range(i, len(s)):

        #         if s[j] not in substr:
        #             substr.append(s[j])
        #         else:
        #             break

        #     length = max(length, len(substr))

        # return length

        if len(s) <= 1:
            return len(s)

        last_index = {}
        start = 0
        length = 0

        for i, char in enumerate(s):
            if char in last_index and last_index[char] >= start:
                start = last_index[char] + 1
            
            last_index[char] = i
            length = max(length, i - start + 1)

        return length