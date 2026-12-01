# https://leetcode.com/problems/ugly-number-iii/?envType=daily-question&envId=2026-12-01
# Ugly Number III

class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        
        ab = lcm(a, b)
        bc = lcm(b, c)
        ac = lcm(a, c)
        abc = lcm(a, b, c)

        left, right = 1, n * min(a, b, c)

        while left < right:
            mid = (left + right) // 2

            count = (
                mid // a + mid // b + mid // c
                - mid // ab - mid // bc - mid // ac
                + mid // abc
            )

            if count >= n:
                right = mid
            else:
                left = mid + 1

        return left