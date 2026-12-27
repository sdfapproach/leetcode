# https://leetcode.com/problems/traffic-signal-color/?envType=daily-question&envId=2026-12-27
# Traffic Signal Color

class Solution:
    def trafficSignal(self, timer: int) -> str:
        
        if timer == 0:
            return "Green"
        if timer == 30:
            return "Orange"
        if 30 < timer <= 90:
            return "Red"

        return "Invalid"