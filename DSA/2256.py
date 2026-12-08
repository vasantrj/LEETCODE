"""
Problem: Minimum Average Difference
LeetCode ID: 2256
Pattern: Prefix Sum
Difficulty: Medium
Time Complexity: O(n)
Space Complexity: O(1)

Approach:
1. For each index i, the left part is nums[0..i] and the right part is
   nums[i+1..n-1]. Both averages use integer (floor) division.
2. Compute the total sum once, then maintain a running left sum while
   iterating. The right sum is total - left_sum.
3. If the right part is empty (i == n - 1), its average is defined as 0.
4. Track the minimum absolute difference between the two averages.
   Use a strict '<' comparison so the smallest index is kept on ties.
5. Return the index with the minimum average difference.
"""

class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        total = sum(nums)
        left_sum = 0
        best_diff = float('inf')
        best_idx = 0

        for i in range(n):
            left_sum += nums[i]
            left_avg = left_sum // (i + 1)

            right_count = n - i - 1
            right_avg = (total - left_sum) // right_count if right_count else 0

            diff = abs(left_avg - right_avg)
            if diff < best_diff:
                best_diff = diff
                best_idx = i

        return best_idx