"""
Problem: Regular Expression Matching
LeetCode ID: 10
Pattern: Dynamic Programming (2D, suffix-based)
Difficulty: Hard
Time Complexity: O(m * n), where m = len(s), n = len(p)
Space Complexity: O(m * n)

Approach:
1. Define dp[i][j] as True if the suffix s[i:] matches the suffix p[j:].
   The base case is dp[m][n] = True (both strings fully consumed).
2. Fill the table bottom-up, with i from m down to 0 and j from n - 1
   down to 0, so every state depends only on already-computed states.
3. At each (i, j), check whether the current characters match:
   i < m and p[j] is either s[i] or '.'.
4. If the next pattern character p[j + 1] is '*', there are two options:
   - use zero copies of p[j], which gives dp[i][j + 2]
   - if the current characters match, consume one s[i] and stay on the
     same pattern position, which gives dp[i + 1][j]
   dp[i][j] is True if either option works.
5. Otherwise, the current characters must match and the rest must match
   too: dp[i][j] = first and dp[i + 1][j + 1].
6. The answer is dp[0][0].
"""

class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        m, n = len(s), len(p)
        dp = [[False] * (n + 1) for _ in range(m + 1)]
        dp[m][n] = True

        for i in range(m, -1, -1):
            for j in range(n - 1, -1, -1):
                first = i < m and p[j] in (s[i], '.')
                if j + 1 < n and p[j + 1] == '*':
                    dp[i][j] = dp[i][j + 2] or (first and dp[i + 1][j])
                else:
                    dp[i][j] = first and dp[i + 1][j + 1]

        return dp[0][0]