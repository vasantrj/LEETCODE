"""
Problem: Longest Non-Decreasing Subarray After Replacing at Most One Element
LeetCode ID: 3738
Pattern: Array / Prefix and Suffix Arrays
Difficulty: Medium
Time Complexity: O(n)
Space Complexity: O(n)

Approach:
1. Build a left array, where left[i] is the length of the non-decreasing
   subarray ending at index i.
2. Build a right array, where right[i] is the length of the non-decreasing
   subarray starting at index i.
3. Treat each index i as the element to be replaced.
4. Extend the run on the left or the run on the right by one element.
5. If nums[i - 1] <= nums[i + 1], join both runs through the replaced element.
6. Return the maximum length found.
"""

class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        left = [1] * n
        right = [1] * n

        for i in range(1, n):
            if nums[i - 1] <= nums[i]:
                left[i] = left[i - 1] + 1

        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                right[i] = right[i + 1] + 1

        ans = 1
        for i in range(n):
            if i > 0:
                ans = max(ans, left[i - 1] + 1)
            if i < n - 1:
                ans = max(ans, right[i + 1] + 1)
            if 0 < i < n - 1 and nums[i - 1] <= nums[i + 1]:
                ans = max(ans, left[i - 1] + 1 + right[i + 1])

        return ans
    