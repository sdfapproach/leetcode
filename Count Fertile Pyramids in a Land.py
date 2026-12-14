# https://leetcode.com/problems/count-fertile-pyramids-in-a-land/?envType=daily-question&envId=2026-12-14
# Count Fertile Pyramids in a Land

class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        
        n = len(grid[0])

        def count(rows):
            prev = [0] * (n + 2)
            ans = 0

            for row in rows:
                curr = [0] * (n + 2)

                for j, val in enumerate(row, 1):
                    if val == 1:
                        curr[j] = 1 + min(
                            prev[j - 1],
                            prev[j],
                            prev[j + 1]
                        )

                        ans += curr[j] - 1

                prev = curr

            return ans

        return count(reversed(grid)) + count(grid)