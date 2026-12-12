# https://leetcode.com/problems/maximum-product-of-three-elements-after-one-replacement/?envType=daily-question&envId=2026-12-12
# Maximum Product of Three Elements After One Replacement

class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        
        first = second = 0

        for num in nums:
            x = abs(num)

            if x >= first:
                second = first
                first = x
            elif x > second:
                second = x

        return first * second * 100000