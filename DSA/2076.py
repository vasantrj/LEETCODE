"""
Problem: Process Restricted Friend Requests
LeetCode ID: 2076
Pattern: Union-Find (Disjoint Set Union)
Difficulty: Hard
Time Complexity: O(R * M * α(n)), where R = len(requests), M = len(restrictions)
Space Complexity: O(n)

Approach:
1. Treat each person as a node in a DSU; each connected component is a
   group of direct or indirect friends.
2. For each request (u, v), find the roots pu and pv. If they are already
   equal, the two are already in the same group, so the request is
   trivially successful.
3. Otherwise, scan every restriction (x, y). If x and y lie in the two
   groups being merged (one in pu's group, the other in pv's group),
   merging would make them friends, so the request is rejected.
4. If no restriction is violated, approve the request and union the
   two groups.
5. Record True or False for each request in order and return the result.
"""

class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        parent = list(range(n))

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]  # path halving
                x = parent[x]
            return x

        result = []
        for u, v in requests:
            pu, pv = find(u), find(v)

            if pu == pv:
                result.append(True)
                continue

            ok = True
            for x, y in restrictions:
                px, py = find(x), find(y)
                if (px == pu and py == pv) or (px == pv and py == pu):
                    ok = False
                    break

            if ok:
                parent[pu] = pv
            result.append(ok)

        return result