"""
Problem: Count Fertile Pyramids in a Land
LeetCode ID: 2088
Pattern: Dynamic Programming / Grid
Difficulty: Hard
Time Complexity: O(m * n)
Space Complexity: O(m * n)

Approach:
1. Let dp[i][j] be the largest height of a pyramid with its apex at (i, j)
   that grows downward. If grid[i][j] == 1:
   dp[i][j] = 1 + min(dp[i+1][j-1], dp[i+1][j], dp[i+1][j+1]).
   Cells outside the grid count as 0, so apexes on the bottom row or the
   left/right edges get dp = 1. A cell with value 0 has dp = 0.
2. A pyramid needs height >= 2, and an apex with max height h supports
   pyramids of heights 2 through h, so each cell contributes dp[i][j] - 1.
3. Inverse pyramids are counted by reversing the row order and running
   the same routine.
4. Return the sum of both counts.
"""

from typing import List
class Solution:
    def countPyramids(self, grid: List[List[int]]) -> int:
        def count(g):
            m, n = len(g), len(g[0])
            dp = [[0] * n for _ in range(m)]
            total = 0
            for i in range(m - 1, -1, -1):
                for j in range(n):
                    if g[i][j] == 0:
                        continue
                    if i == m - 1 or j == 0 or j == n - 1:
                        dp[i][j] = 1
                    else:
                        dp[i][j] = 1 + min(dp[i + 1][j - 1], dp[i + 1][j], dp[i + 1][j + 1])
                    total += dp[i][j] - 1
            return total

        return count(grid) + count(grid[::-1])