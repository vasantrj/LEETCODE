"""
Problem: Maximum Product of Three Elements After One Replacement
LeetCode ID: 3732
Pattern: Math / Greedy / Sorting
Difficulty: Medium
Time Complexity: O(n log n)
Space Complexity: O(n)

Approach:
1. Exactly one element must be replaced by any value in [-10^5, 10^5],
   so the replacement can always be chosen as +10^5 or -10^5 to make
   the product positive.
2. The best product is therefore 10^5 * |b * c|, where b and c are the
   other two chosen elements at distinct indices.
3. Maximize |b * c| by taking the two largest absolute values in nums.
4. Since every |x| <= 10^5, replacing an element with +/-10^5 is never
   worse than keeping the original triple, so no other case needs checking.
5. Sort the absolute values and return 10^5 * a[-1] * a[-2].
"""

class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        a = sorted(abs(x) for x in nums)
        return 100000 * a[-1] * a[-2]
    