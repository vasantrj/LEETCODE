"""
Problem: Match Substring After Replacement
LeetCode ID: 2301
Pattern: Sliding Window / Hash Set
Difficulty: Hard
Time Complexity: O(n * m)
Space Complexity: O(k)

Approach:
1. Each mapping [old, new] allows a character 'old' in sub to be replaced
   with 'new'. Store these as (old, new) pairs in a set for O(1) lookup.
2. Slide a window of length m = len(sub) across s.
3. For each window, compare sub[j] with s[i + j]. A position matches if the
   characters are equal or (sub[j], s[i + j]) is an allowed replacement.
4. If every position in a window matches, return True.
5. If no window matches, return False.

Note: Replacements apply only to characters in sub, and each character can
be replaced at most once, so no chained replacements are needed.
"""

class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        allowed = {(old, new) for old, new in mappings}
        m = len(sub)

        for i in range(len(s) - m + 1):
            for j in range(m):
                a, b = sub[j], s[i + j]
                if a != b and (a, b) not in allowed:
                    break
            else:
                return True
        return False
    