"""
Problem: Minimum Number of Food Buckets to Feed the Hamsters
LeetCode ID: 2086
Pattern: Greedy / Linear Scan
Difficulty: Medium
Time Complexity: O(n)
Space Complexity: O(1)

Approach:
1. Scan the string left to right. Every hamster 'H' needs a bucket on
   an adjacent cell (left or right).
2. If the hamster is already fed by the last bucket placed on its left
   (last == i - 1), skip it.
3. Otherwise, prefer placing a bucket on the right (i + 1) if it is empty,
   since that bucket can also feed a hamster at i + 2.
4. If the right is blocked, fall back to placing a bucket on the left
   (i - 1) if it is empty.
5. If both neighbors are blocked (edge or another 'H'), the hamster
   cannot be fed, so return -1.
6. Track only the index of the last bucket placed, avoiding any
   modification of the input.
"""


class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        s = list(hamsters)
        n = len(s)
        count = 0
        for i in range(n):
            if s[i] != 'H':
                continue
            if i > 0 and s[i - 1] == 'B':
                continue
            if i + 1 < n and s[i + 1] == '.':
                s[i + 1] = 'B'
                count += 1
            elif i > 0 and s[i - 1] == '.':
                s[i - 1] = 'B'
                count += 1
            else:
                return -1

        return count