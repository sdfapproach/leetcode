# https://leetcode.com/problems/maximum-number-of-items-from-sale-ii/?envType=daily-question&envId=2026-11-28
# Maximum Number of Items From Sale II

class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        
        m = max(f for f, _ in items)
        min_price = min(p for _, p in items)

        freq = [0] * (m + 1)
        gain = [0] * (m + 1)

        for f, p in items:
            freq[f] += 1

        for f in range(1, m + 1):
            if freq[f]:
                gain[f] = sum(
                    freq[j] for j in range(f, m + 1, f)
                ) - 1

        items.sort(key=lambda item: item[1])

        answer = 0

        for f, p in items:
            if p >= 2 * min_price:
                break

            count = min(gain[f], budget // p)

            answer += count * 2
            budget -= count * p

        answer += budget // min_price

        return answer