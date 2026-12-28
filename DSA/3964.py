"""
Problem: Minimum Lights to Illuminate a Road
LeetCode ID: 3964
Pattern: Difference Array / Prefix Sum / Greedy
Difficulty: Medium
Time Complexity: O(n)
Space Complexity: O(n)

Approach:
1. Each light with value v > 0 illuminates the range
   [i - v, i + v], clipped to the boundaries of the road.
2. Use a difference array to mark the start and end of each
   illuminated range in O(1) time.
3. Traverse the road while keeping a running sum to determine
   whether each position is covered.
4. Count the length of each consecutive uncovered segment.
5. Each additional light can cover at most 3 consecutive positions,
   so a segment of length gap needs (gap + 2) // 3 lights.
6. Add the lights needed for every segment, including any
   uncovered segment at the end of the road.
"""


class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        for i, v in enumerate(lights):
            if v > 0:
                diff[max(0, i - v)] += 1
                diff[min(n, i + v + 1)] -= 1

        ans = cover = gap = 0
        for i in range(n):
            cover += diff[i]
            if cover == 0:
                gap += 1
            else:
                ans += (gap + 2) // 3
                gap = 0

        return ans + (gap + 2) // 3

    