"""
Problem: Subsequence After One Replacement
LeetCode ID: 3983
Pattern: Two Pointers / Prefix-Suffix Greedy Matching
Difficulty: Medium
Time Complexity: O(n + m)
Space Complexity: O(n)

Approach:
1. t can be formed from s with one extra character exactly when at most
   one character of t is left unmatched by s.
2. Build pre[i]: the number of characters of t matched greedily from the
   left using s[:i].
3. Build suf[i]: the number of characters of t matched greedily from the
   right using s[i:].
4. For each split point i in [0, n], the prefix and suffix matches are
   disjoint in s, and the one skipped character of t in between is
   covered by the single allowed change.
5. If pre[i] + suf[i] >= len(t) - 1 for any i, return True;
   otherwise, return False.
"""


class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        pre = [0] * (n + 1)
        j = 0
        for i in range(n):
            if j < m and s[i] == t[j]:
                j += 1
            pre[i + 1] = j
        suf = [0] * (n + 1)
        j = 0
        for i in range(n - 1, -1, -1):
            if j < m and s[i] == t[m - 1 - j]:
                j += 1
            suf[i] = j
        for i in range(n + 1):
            if pre[i] + suf[i] >= m - 1:
                return True
        return False