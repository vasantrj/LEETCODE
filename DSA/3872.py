"""
Problem: Longest Arithmetic Sequence After Changing At Most One Element
LeetCode ID: 3872
Pattern: Array / Prefix and Suffix Decomposition
Difficulty: Medium
Time Complexity: O(n)
Space Complexity: O(n)

Approach:
1. Build left[i], the length of the longest arithmetic subarray ending at i.
2. Build right[i], the length of the longest arithmetic subarray starting at i.
3. Try each index as the replaced element, extending the run on its left
   or on its right by one.
4. To join both sides, the common difference must be
   (nums[i+1] - nums[i-1]) / 2 and must be an integer.
5. Use each side's run length if its difference matches; otherwise,
   count only the immediate neighbor.
6. Return the maximum length found.
"""


from typing import List
class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        left = [1] * n
        left[1] = 2
        for i in range(2, n):
            if nums[i] - nums[i-1] == nums[i-1] - nums[i-2]:
                left[i] = left[i-1] + 1
            else:
                left[i] = 2
        right = [1] * n
        right[n-2] = 2
        for i in range(n-3, -1, -1):
            if nums[i+2] - nums[i+1] == nums[i+1] - nums[i]:
                right[i] = right[i+1] + 1
            else:
                right[i] = 2
        ans = 0
        for i in range(n):
            if i > 0:
                ans = max(ans, left[i-1] + 1)
            if i < n - 1:
                ans = max(ans, right[i+1] + 1)
            if 0 < i < n - 1:
                gap = nums[i+1] - nums[i-1]
                if gap % 2:
                    continue
                d = gap // 2
                l = r = 1
                if i >= 2 and nums[i-1] - nums[i-2] == d:
                    l = left[i-1]
                if i + 2 < n and nums[i+2] - nums[i+1] == d:
                    r = right[i+1]
                ans = max(ans, l + 1 + r)
        return ans
    