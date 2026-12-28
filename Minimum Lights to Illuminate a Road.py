# https://leetcode.com/problems/minimum-lights-to-illuminate-a-road/?envType=daily-question&envId=2026-12-28
# Minimum Lights to Illuminate a Road

class Solution:
    def minLights(self, lights: list[int]) -> int:
        
        n = len(lights)
        diff = [0] * (n + 1)

        for i, v in enumerate(lights):
            if v > 0:
                diff[max(0, i - v)] += 1
                diff[min(n, i + v + 1)] -= 1

        ans = 0
        active = 0
        covered = -1

        for i in range(n):
            active += diff[i]

            if active == 0 and i > covered:
                ans += 1
                covered = i + 2

        return ans