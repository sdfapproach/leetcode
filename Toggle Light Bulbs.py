# https://leetcode.com/problems/toggle-light-bulbs/?envType=daily-question&envId=2026-12-26
# Toggle Light Bulbs

class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        return sorted([n for n, f in (Counter(bulbs)).items() if f%2 != 0])
