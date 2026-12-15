"""
Problem: Find All Groups of Farmland
LeetCode ID: 1992
Pattern: Matrix / Grid Scan
Difficulty: Medium
Time Complexity: O(m * n)
Space Complexity: O(1) extra (excluding output)

Approach:
1. Farmland groups are rectangles that never touch each other, not even
   adjacently (4-directionally).
2. Scan the grid in row-major order. A cell with value 1 that has no 1 above
   it and no 1 to its left is the top-left corner of a new group.
3. From that corner, walk down the column to find the last row, and walk
   right along the row to find the last column. This gives the
   bottom-right corner.
4. Cells inside the rectangle other than the top-left corner are skipped
   automatically, since each has a 1 above or to the left.
5. Append [top, left, bottom, right] for each group to the result.
"""

class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        m, n = len(land), len(land[0])
        res = []
        for i in range(m):
            for j in range(n):
                if land[i][j] == 1:
                    # Not a top-left corner if farmland is above or to the left
                    if (i > 0 and land[i - 1][j] == 1) or (j > 0 and land[i][j - 1] == 1):
                        continue

                    # Extend down and right to find the bottom-right corner
                    r, c = i, j
                    while r + 1 < m and land[r + 1][j] == 1:
                        r += 1
                    while c + 1 < n and land[i][c + 1] == 1:
                        c += 1
                    res.append([i, j, r, c])
        return res