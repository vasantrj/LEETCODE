"""
Problem: Bulb Switcher II
LeetCode ID: 672
Pattern: Math / Case Analysis
Difficulty: Medium
Time Complexity: O(1)
Space Complexity: O(1)

Approach:
1. Pressing a button twice cancels out, and the order of presses does not matter.
2. Pressing any two of the first three buttons has the same effect as pressing the third.
3. The first 3 bulbs determine the state of all bulbs, so cap n at 3.
4. Return the number of reachable states based on n and presses.
"""

class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        n = min(n, 3)

        if presses == 0:
            return 1
        if n == 1:
            return 2
        if n == 2:
            return 3 if presses == 1 else 4
        if presses == 1:
            return 4
        if presses == 2:
            return 7
        return 8