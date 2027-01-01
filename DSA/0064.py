"""
Problem: Minimum Path Sum
LeetCode ID: 64
Pattern: Dynamic Programming / Grid
Difficulty: Medium
Time Complexity: O(m × n)
Space Complexity: O(n)

Approach:
1. Only right and down moves are allowed, so each cell can be reached
   only from the top or from the left.
2. Use a 1D array where dp[j] stores the minimum path sum to column j.
3. For the first column, add the current value to the sum from above.
4. For every other cell, add its value to the smaller of the sum from
   above (dp[j]) and the sum from the left (dp[j - 1]).
5. Return the last element, which is the minimum sum to the bottom-right.
"""

class Solution:
    def minPathSum(self, grid: list[list[int]]) -> int:
        dp = [float('inf')] * len(grid[0])
        dp[0] = 0
        for row in grid:
            dp[0] += row[0]
            for j in range(1, len(row)):
                dp[j] = row[j] + min(dp[j], dp[j - 1])
        return dp[-1]
        