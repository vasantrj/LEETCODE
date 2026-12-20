"""
Problem: Sum of Subarray Ranges
LeetCode ID: 2104
Pattern: Monotonic Stack / Contribution Technique
Difficulty: Medium
Time Complexity: O(n)
Space Complexity: O(n)

Approach:
1. The range of a subarray is max - min, so the answer equals
   (sum of all subarray maxes) - (sum of all subarray mins).
2. For each element, count the subarrays in which it is the max (or min)
   using a monotonic stack: left = choices for the left boundary,
   right = choices for the right boundary.
3. Each element contributes nums[i] * left * right to the total.
4. Handle duplicates by popping on <= (or >=) so equal values are
   attributed only to the rightmost occurrence.
5. Use a sentinel (inf / -inf) at index n to flush the remaining stack.
6. Return sum of maxes minus sum of mins.
"""


class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)
        def sum_of_extremes(is_max: bool) -> int:
            total = 0
            stack = [] 
            for i in range(n + 1):
                cur = nums[i] if i < n else (float('inf') if is_max else float('-inf'))
                while stack and (nums[stack[-1]] <= cur if is_max else nums[stack[-1]] >= cur):
                    mid = stack.pop()
                    left = mid - (stack[-1] if stack else -1)
                    right = i - mid
                    total += nums[mid] * left * right
                stack.append(i)
            return total
        return sum_of_extremes(True) - sum_of_extremes(False)

    