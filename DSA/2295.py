"""
Problem: Replace Elements in an Array
LeetCode ID: 2295
Pattern: Hash Map / Index Lookup
Difficulty: Medium
Time Complexity: O(n + m)
Space Complexity: O(n)

Approach:
1. Build a hash map from each value in nums to its index.
2. For each operation [old, new], look up the index of old in the map.
3. Overwrite nums at that index with new.
4. Remove old from the map and map new to the same index, so later
   operations that reference new can still find it.
5. Return the modified nums after all operations are applied.
"""

class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        pos = {v: i for i, v in enumerate(nums)}

        for old, new in operations:
            i = pos.pop(old)
            nums[i] = new
            pos[new] = i

        return nums