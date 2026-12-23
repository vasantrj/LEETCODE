"""
Problem: Total Appeal of A String
LeetCode ID: 2262
Pattern: String / Hash Map / Contribution Counting
Difficulty: Hard
Time Complexity: O(n)
Space Complexity: O(1)

Approach:
1. The appeal of a string is the number of distinct characters in it.
2. Keep a running sum of the appeal of all substrings ending at the current index.
3. Store the last index where each character appeared (-1 if not seen yet).
4. The current character adds 1 to the appeal of only those substrings that
   start after its previous occurrence, so add (i - last index) to the running sum.
5. Add the running sum to the total and update the character's last index.
6. Return the total.
"""

class Solution:
    def appealSum(self, s: str) -> int:
        last = {}
        total = cur = 0
        for i, c in enumerate(s):
            cur += i - last.get(c, -1)
            last[c] = i
            total += cur
        return total
    