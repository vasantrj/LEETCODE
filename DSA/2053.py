"""
Problem: Kth Distinct String in an Array
LeetCode ID: 2053
Pattern: Hash Map / Frequency Counting
Difficulty: Easy
Time Complexity: O(n)
Space Complexity: O(n)

Approach:
1. Count the frequency of each string using Counter.
2. Traverse the array in its original order.
3. Each time a string with frequency 1 is found, decrement k.
4. When k becomes 0, return the current string.
5. If there are fewer than k distinct strings, return an empty string.
"""


from collections import Counter
class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        count = Counter(arr)
        for s in arr:
            if count[s] == 1:
                k -= 1
                if k == 0:
                    return s
        return ""
    