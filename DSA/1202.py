"""
Problem: Smallest String With Swaps
LeetCode ID: 1202
Pattern: Union-Find (DSU) / Sorting
Difficulty: Medium
Time Complexity: O(n log n + m * α(n))
Space Complexity: O(n)

Approach:
1. Indices connected by swap pairs (directly or transitively) can be
   rearranged into any order among themselves.
2. Use Union-Find to group indices into connected components.
3. For each component, collect its indices (already in increasing order)
   and sort its characters.
4. Assign the smallest characters to the earliest indices of the component.
5. Join the result list into the final string.
"""

from collections import defaultdict

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        parent = list(range(n))
        rank = [0] * n

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]  # path halving
                x = parent[x]
            return x

        def union(a: int, b: int) -> None:
            ra, rb = find(a), find(b)
            if ra == rb:
                return
            if rank[ra] < rank[rb]:
                ra, rb = rb, ra
            parent[rb] = ra
            if rank[ra] == rank[rb]:
                rank[ra] += 1

        for a, b in pairs:
            union(a, b)

        groups = defaultdict(list)
        for i in range(n):
            groups[find(i)].append(i)

        res = [''] * n
        for indices in groups.values():
            chars = sorted(s[i] for i in indices)
            for idx, ch in zip(indices, chars):
                res[idx] = ch

        return ''.join(res)