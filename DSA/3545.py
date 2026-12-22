"""
Problem: Minimum Deletions for At Most K Distinct Characters
LeetCode ID: 3545
Pattern: Greedy / Frequency Counting / Sorting
Difficulty: Easy
Time Complexity: O(n)
Space Complexity: O(1)

Approach:
1. Count the frequency of each character in the string.
2. Sort the frequencies in descending order.
3. Keep the k most frequent characters, as this minimizes deletions.
4. Return the sum of the remaining frequencies. If there are at most
   k distinct characters, the sum is 0.

Note: s contains only lowercase English letters, so there are at most
26 frequencies. Sorting them takes constant time.
"""

from collections import Counter

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = sorted(Counter(s).values(), reverse=True)
        return sum(freq[k:])