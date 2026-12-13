"""
Problem: Replace All Digits with Characters
LeetCode ID: 1844
Pattern: String / Simulation
Difficulty: Easy
Time Complexity: O(n)
Space Complexity: O(n)

Approach:
1. The string alternates letters (even indices) and digits (odd indices).
2. Every digit at index i is replaced by shift(s[i - 1], s[i]),
   i.e., the preceding letter moved forward by that digit.
3. Convert the string to a list so characters can be overwritten.
4. Iterate over odd indices only, compute chr(ord(s[i - 1]) + int(s[i])),
   and store it at position i.
5. Even indices are never modified, so s[i - 1] is always the original letter.
6. Join the list and return the result. The problem guarantees the shift
   never goes past 'z', so no wraparound handling is needed.
"""

class Solution:
    def replaceDigits(self, s: str) -> str:
        res = list(s)
        for i in range(1, len(s), 2):
            res[i] = chr(ord(s[i - 1]) + int(s[i]))
        return "".join(res)