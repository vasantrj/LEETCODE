"""
Problem: Traffic Signal Color
LeetCode ID: 3894
Pattern: Conditional Logic
Difficulty: Easy
Time Complexity: O(1)
Space Complexity: O(1)

Approach:
1. If the timer is 0, return "Green".
2. If the timer is 30, return "Orange".
3. If the timer is greater than 30 and at most 90, return "Red".
4. For any other value, return "Invalid".
"""


class Solution:
    def trafficSignal(self, timer: int) -> str:
        if timer == 0:
            return "Green"
        if timer == 30:
            return "Orange"
        if 30 < timer <= 90:
            return "Red"
        return "Invalid"