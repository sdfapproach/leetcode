# https://leetcode.com/problems/minimum-cost-to-divide-array-into-subarrays/?envType=daily-question&envId=2026-12-18
# Minimum Cost to Divide Array Into Subarrays

class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        
        total = sum(cost)
        prefix_nums = prefix_cost = 0
        dp = 0

        hull = deque([(0, k * total)])

        for num, c in zip(nums, cost):
            prefix_nums += num
            prefix_cost += c

            x = prefix_nums

            while len(hull) >= 2:
                m1, b1 = hull[0]
                m2, b2 = hull[1]

                if m1 * x + b1 < m2 * x + b2:
                    break

                hull.popleft()

            m, b = hull[0]
            dp = x * prefix_cost + m * x + b

            m3 = -prefix_cost
            b3 = dp + k * (total - prefix_cost)

            while len(hull) >= 2:
                m1, b1 = hull[-2]
                m2, b2 = hull[-1]

                if (b2 - b1) * (m2 - m3) < (b3 - b2) * (m1 - m2):
                    break

                hull.pop()

            hull.append((m3, b3))

        return dp