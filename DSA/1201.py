"""
Problem: Ugly Number III
LeetCode ID: 1201
Pattern: Binary Search on Answer / Inclusion-Exclusion
Difficulty: Medium
Time Complexity: O(log(2 * 10^9))
Space Complexity: O(1)

Approach:
1. For a candidate value x, the count of integers in [1, x] divisible by
   a, b, or c is computed with inclusion-exclusion:
   x//a + x//b + x//c - x//lcm(a,b) - x//lcm(b,c) - x//lcm(a,c)
   + x//lcm(a,b,c).
2. This count is monotonically non-decreasing in x, so binary search for
   the smallest x whose count is at least n.
3. That smallest x must itself be divisible by a, b, or c (otherwise x - 1
   would already have count >= n), so it is the nth ugly number.
4. The answer is bounded by 2 * 10^9 per the problem constraints.
"""

from math import gcd

class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        def lcm(x: int, y: int) -> int:
            return x // gcd(x, y) * y

        ab = lcm(a, b)
        bc = lcm(b, c)
        ac = lcm(a, c)
        abc = lcm(ab, c)

        def count(x: int) -> int:
            return (x // a + x // b + x // c
                    - x // ab - x // bc - x // ac
                    + x // abc)

        lo, hi = 1, 2 * 10**9
        while lo < hi:
            mid = (lo + hi) // 2
            if count(mid) >= n:
                hi = mid
            else:
                lo = mid + 1
        return lo