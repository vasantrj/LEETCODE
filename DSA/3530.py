"""
Problem: Maximum Profit from Valid Topological Order in DAG
LeetCode ID: 3530
Pattern: Bitmask DP / Topological Order
Difficulty: Hard
Time Complexity: O(n * 2^n)
Space Complexity: O(2^n)

Approach:
1. Store each node's direct predecessors as a bitmask.
2. Let dp[mask] be the maximum profit from placing exactly
   the nodes in mask at the start of a topological order.
3. A node can be added if it is not in mask and all of its
   predecessors are already in mask.
4. The added node takes position popcount(mask) + 1, so it
   contributes score[node] * position to the profit.
5. Process masks layer by layer by size, using NumPy to
   update many states at once.
6. Return dp for the mask containing all nodes.
"""

import numpy as np

class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        pred = [0] * n
        for u, v in edges:
            pred[v] |= 1 << u

        size = 1 << n

        # Number of set bits in every mask
        cnt = np.zeros(size, dtype=np.int8)
        for i in range(n):
            cnt[1 << i : 2 << i] = cnt[: 1 << i] + 1

        # -1 marks an unreachable mask
        dp = np.full(size, -1, dtype=np.int64)
        dp[0] = 0

        for k in range(n):
            layer = np.flatnonzero((cnt == k) & (dp >= 0))
            cur = dp[layer]

            for i in range(n):
                bit = 1 << i
                need = pred[i]

                # All predecessors are present and i is not yet placed
                ok = (layer & (need | bit)) == need
                nxt = layer[ok] | bit

                dp[nxt] = np.maximum(dp[nxt], cur[ok] + score[i] * (k + 1))

        return int(dp[-1])