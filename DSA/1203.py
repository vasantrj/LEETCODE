"""
Problem: Sort Items by Groups Respecting Dependencies
LeetCode ID: 1203
Pattern: Graph / Topological Sort (Two-Level)
Difficulty: Hard
Time Complexity: O(n + m + E)
Space Complexity: O(n + m + E)

Approach:
1. Give every ungrouped item (group == -1) its own new unique group,
   so every item belongs to exactly one group.
2. Build two dependency graphs from beforeItems:
   - Item graph: edge b -> i for every b in beforeItems[i].
   - Group graph: edge group[b] -> group[i] whenever b and i are in
     different groups.
3. Run Kahn's topological sort on the item graph and on the group graph.
   If either has a cycle (order shorter than node count), return [].
4. Bucket the items by group, keeping their global item topological order,
   so same-group dependencies are respected inside each bucket.
5. Concatenate the buckets following the group topological order.
"""

from collections import defaultdict, deque

class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        item_graph = defaultdict(list)
        group_graph = defaultdict(list)
        item_indeg = [0] * n
        group_indeg = [0] * m

        for i in range(n):
            for b in beforeItems[i]:
                item_graph[b].append(i)
                item_indeg[i] += 1
                if group[b] != group[i]:
                    group_graph[group[b]].append(group[i])
                    group_indeg[group[i]] += 1

        def topo(nodes, graph, indeg):
            q = deque(v for v in nodes if indeg[v] == 0)
            order = []
            while q:
                u = q.popleft()
                order.append(u)
                for v in graph[u]:
                    indeg[v] -= 1
                    if indeg[v] == 0:
                        q.append(v)
            return order if len(order) == len(nodes) else []

        item_order = topo(range(n), item_graph, item_indeg)
        group_order = topo(range(m), group_graph, group_indeg)
        if not item_order or not group_order:
            return []

        buckets = defaultdict(list)
        for item in item_order:
            buckets[group[item]].append(item)

        res = []
        for g in group_order:
            res.extend(buckets[g])
        return res
    