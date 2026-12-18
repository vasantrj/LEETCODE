"""
Problem: Minimum Cost to Divide Array Into Subarrays
LeetCode ID: 3500
Pattern: Dynamic Programming / Prefix Sums
Difficulty: Hard
Time Complexity: O(n^2)
Space Complexity: O(n)

Approach:
1. The i-th subarray (1-indexed) covering nums[l..r] costs
   (sum(nums[1..r]) + k * i) * sum(cost[l..r]).
   Let S and C be prefix sums of nums and cost.
2. The k * i term depends on the subarray's index, which a normal DP
   would have to track. Instead, rewrite i * costSum_i as costSum_i added
   once for each subarray with index <= i.
3. Regrouping, each subarray starting at l contributes
   k * (C[n] - C[l-1]), the total cost from its start to the array's end.
   This no longer depends on the subarray index.
4. Define dp[j] as the minimum cost to split the first j elements:
   dp[j] = min over i < j of
           dp[i] + S[j] * (C[j] - C[i]) + k * (C[n] - C[i])
5. The answer is dp[n].
6. Optimization: the transition is a query over lines with slope -C[i],
   so the Convex Hull Trick could reduce this to O(n log n) or O(n).
   O(n^2) is sufficient for n <= 1000.
"""


class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        S = [0] * (n + 1)
        C = [0] * (n + 1)
        for i in range(n):
            S[i + 1] = S[i] + nums[i]
            C[i + 1] = C[i] + cost[i]
        INF = float('inf')
        dp = [INF] * (n + 1)
        dp[0] = 0
        for j in range(1, n + 1):
            for i in range(j):
                val = dp[i] + S[j] * (C[j] - C[i]) + k * (C[n] - C[i])
                if val < dp[j]:
                    dp[j] = val
        return dp[n]