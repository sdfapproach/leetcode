# https://leetcode.com/problems/longest-non-decreasing-subarray-after-replacing-at-most-one-element/?envType=daily-question&envId=2026-12-16
# Longest Non-Decreasing Subarray After Replacing at Most One Element

class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        
        n = len(nums)
        prev = 0
        dp0 = dp1 = 1
        ans = 1

        for i in range(1, n):
            if nums[i] >= nums[i - 1]:
                new0 = dp0 + 1
                new1 = dp1 + 1
            else:
                new0 = 1
                new1 = 2

            if i >= 2 and nums[i] >= nums[i - 2]:
                new1 = max(new1, prev + 2)

            prev, dp0, dp1 = dp0, new0, new1

            ans = max(ans, dp1, dp0 + 1)

        return min(ans, n)