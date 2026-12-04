"""
Problem: First Matching Character From Both Ends
LeetCode ID: 3884
Pattern: String / Two Pointers
Difficulty: Easy
Time Complexity: O(n)
Space Complexity: O(1)

Approach:
1. For each index i, its mirror position from the other end is n - 1 - i.
2. Compare s[i] with s[n - 1 - i].
3. Return the first i where the two characters match.
4. For odd-length strings, the middle index mirrors itself, so it always
   matches and the loop naturally handles that case.
5. If no index matches, return -1.
"""

class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        n = len(s)
        for i in range(n):
            if s[i] == s[n - 1 - i]:
                return i
        return -1