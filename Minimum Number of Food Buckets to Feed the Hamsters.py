# https://leetcode.com/problems/minimum-number-of-food-buckets-to-feed-the-hamsters/?envType=daily-question&envId=2026-12-07
# Minimum Number of Food Buckets to Feed the Hamsters

class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        
        arr = list(hamsters)
        n = len(arr)
        ans = 0

        for i in range(n):
            if arr[i] != 'H':
                continue

            if i > 0 and arr[i - 1] == 'B':
                continue

            if i + 1 < n and arr[i + 1] == '.':
                arr[i + 1] = 'B'
                ans += 1

            elif i > 0 and arr[i - 1] == '.':
                arr[i - 1] = 'B'
                ans += 1

            else:
                return -1

        return ans