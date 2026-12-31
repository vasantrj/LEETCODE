"""
Problem: Interleaving String
LeetCode ID: 97
Pattern: Dynamic Programming
Difficulty: Medium
Time Complexity: O(m * n)
Space Complexity: O(min(m, n))

Approach:
1. If len(s1) + len(s2) != len(s3), interleaving is impossible.
2. Swap s1 and s2 if needed so that s2 is the shorter string.
3. Let dp[j] be True if s1[:i] and s2[:j] can form s3[:i + j].
4. Fill the first row using only the characters of s2.
5. For each later row, the current character of s3 can come from s1
   (using dp[j] from the previous row) or from s2 (using dp[j - 1]
   from the current row).
6. Return dp[n], which covers both strings in full.
"""


class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        m, n = len(s1), len(s2)
        if m + n != len(s3):
            return False
        if n > m:
            s1, s2, m, n = s2, s1, n, m
        dp = [False] * (n + 1)
        dp[0] = True
        for j in range(1, n + 1):
            dp[j] = dp[j - 1] and s2[j - 1] == s3[j - 1]
        for i in range(1, m + 1):
            dp[0] = dp[0] and s1[i - 1] == s3[i - 1]
            for j in range(1, n + 1):
                c = s3[i + j - 1]
                dp[j] = (dp[j] and s1[i - 1] == c) or (dp[j - 1] and s2[j - 1] == c)
        return dp[n]
    