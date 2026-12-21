"""
Problem: Check if an Original String Exists Given Two Encoded Strings
LeetCode ID: 2060
Pattern: String / Dynamic Programming (Memoized DFS)
Difficulty: Hard
Time Complexity: O(n * m * D), where D = 1000 bounds the length difference
Space Complexity: O(n * m * D)

Approach:
1. Track the current index in both strings and the difference (diff)
   between the decoded lengths matched by s1 and s2.
2. When a digit run appears, try every possible prefix of it as a number.
   Add it to diff for s1, or subtract it from diff for s2.
3. If diff > 0, s1 is ahead, so consume one letter from s2.
4. If diff < 0, s2 is ahead, so consume one letter from s1.
5. If diff == 0, the current letters in s1 and s2 must be identical.
6. Return True if both strings are fully consumed with diff == 0.
7. Memoize each state to avoid repeated work.
"""


class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n, m = len(s1), len(s2)

        @cache
        def dfs(i: int, j: int, diff: int) -> bool:
            if i == n and j == m:
                return diff == 0

            if i < n and s1[i].isdigit():
                num, k = 0, i
                while k < n and s1[k].isdigit():
                    num = num * 10 + int(s1[k])
                    k += 1
                    if dfs(k, j, diff + num):
                        return True
                return False

            if j < m and s2[j].isdigit():
                num, k = 0, j
                while k < m and s2[k].isdigit():
                    num = num * 10 + int(s2[k])
                    k += 1
                    if dfs(i, k, diff - num):
                        return True
                return False

            if diff > 0:
                return j < m and dfs(i, j + 1, diff - 1)

            if diff < 0:
                return i < n and dfs(i + 1, j, diff + 1)

            return i < n and j < m and s1[i] == s2[j] and dfs(i + 1, j + 1, 0)

        return dfs(0, 0, 0)
    