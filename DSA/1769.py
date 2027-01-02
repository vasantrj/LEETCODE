"""
Problem: Second Largest Digit in a String
LeetCode ID: 1796
Pattern: String / Linear Scan
Difficulty: Easy
Time Complexity: O(n)
Space Complexity: O(1)

Approach:
1. Keep track of the largest and second largest digits, both starting at -1.
2. Traverse the string and consider only the digit characters.
3. If a digit is greater than the largest, move the largest to second
   and store the new digit as the largest.
4. Otherwise, if it lies between the second largest and the largest,
   update the second largest.
5. Return the second largest, which stays -1 if it does not exist.
"""


class Solution:
    def secondHighest(self, s: str) -> int:
        first = second = -1
        for ch in s:
            if ch.isdigit():
                d = int(ch)
                if d > first:
                    first, second = d, first
                elif second < d < first:
                    second = d
        return second