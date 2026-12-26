"""
Problem: Toggle Light Bulbs
LeetCode ID: 3842
Pattern: Hash Set / Simulation
Difficulty: Easy
Time Complexity: O(n + k log k)
Space Complexity: O(k)

Approach:
1. Maintain a set of the bulbs that are currently on.
2. For each bulb, toggle its membership in the set using symmetric difference.
3. A bulb remains in the set only if it is toggled an odd number of times.
4. Return the remaining bulbs in sorted order.
"""


class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        on = set()
        for bulb in bulbs:
            on ^= {bulb}
        return sorted(on)