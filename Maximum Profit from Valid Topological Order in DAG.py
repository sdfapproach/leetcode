# https://leetcode.com/problems/maximum-profit-from-valid-topological-order-in-dag/?envType=daily-question&envId=2026-12-29
# Maximum Profit from Valid Topological Order in DAG

class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        
        pre = [0] * n

        for u, v in edges:
            pre[v] |= 1 << u

        size = 1 << n
        full = size - 1

        dp = [float('-inf')] * size
        dp[0] = 0

        for mask in range(full):
            if dp[mask] == float('-inf'):
                continue

            pos = mask.bit_count() + 1
            remaining = full ^ mask

            while remaining:
                bit = remaining & -remaining
                i = bit.bit_length() - 1
                remaining ^= bit

                if pre[i] & mask == pre[i]:
                    nxt = mask | bit
                    profit = dp[mask] + score[i] * pos

                    if profit > dp[nxt]:
                        dp[nxt] = profit

        return dp[full]