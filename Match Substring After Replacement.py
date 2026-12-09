# https://leetcode.com/problems/match-substring-after-replacement/?envType=daily-question&envId=2026-12-09
# Match Substring After Replacement

class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        
        masks = defaultdict(int)

        for i, c in enumerate(sub):
            masks[c] |= 1 << i

        original = dict(masks)

        for old, new in mappings:
            masks[new] |= original.get(old, 0)

        state = 0
        target = 1 << (len(sub) - 1)

        for c in s:
            state = ((state << 1) | 1) & masks[c]

            if state & target:
                return True

        return False