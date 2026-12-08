# https://leetcode.com/problems/minimum-average-difference/?envType=daily-question&envId=2026-12-08
# Minimum Average Difference

class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        
        n = len(nums)
        total = sum(nums)
        prefix = 0
        min_diff = float('inf')
        ans = 0

        for i, num in enumerate(nums):
            prefix += num

            left_avg = prefix // (i + 1)
            right_avg = (total - prefix) // (n - i - 1) if i < n - 1 else 0

            diff = abs(left_avg - right_avg)

            if diff < min_diff:
                min_diff = diff
                ans = i

                if diff == 0:
                    return ans

        return ans