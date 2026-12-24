"""
Problem: Bulb Switcher
LeetCode ID: 319
Pattern: Math / Perfect Squares
Difficulty: Medium
Time Complexity: O(1)
Space Complexity: O(1)

Approach:
1. Bulb i is toggled once for every divisor of i.
2. A bulb remains on only if it is toggled an odd number of times.
3. Only perfect squares have an odd number of divisors.
4. Return the number of perfect squares from 1 to n, which is isqrt(n).
"""

from math import isqrt

class Solution:
    def bulbSwitch(self, n: int) -> int:
        return isqrt(n)