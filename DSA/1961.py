"""
Problem: Check If String Is a Prefix of Array
LeetCode ID: 1961
Pattern: String / Linear Scan
Difficulty: Easy
Time Complexity: O(min(n, total length of words)), where n = len(s)
Space Complexity: O(1)

Approach:
1. s is a prefix string of words if it equals the concatenation of the
   first k words, for some k, using whole words only.
2. Keep a pointer i for how many characters of s have been matched.
3. For each word, check that it fits within s and equals s[i:i + len(word)].
   If it overruns s or mismatches, return False.
4. Advance i past the word; if i reaches len(s), the words so far form s
   exactly, so return True.
5. If the words run out before s is fully covered, return False.
"""

class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        i = 0
        for w in words:
            end = i + len(w)
            if end > len(s) or s[i:end] != w:
                return False
            i = end
            if i == len(s):
                return True
        return False