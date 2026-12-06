"""
Problem: Valid Arrangement of Pairs
LeetCode ID: 2097
Pattern: Graph / Eulerian Path (Hierholzer's Algorithm)
Difficulty: Hard
Time Complexity: O(E)
Space Complexity: O(E)

Approach:
1. Treat each pair [a, b] as a directed edge a -> b. A valid arrangement
   is an Eulerian path that uses every edge exactly once.
2. Build an adjacency list and track (out-degree - in-degree) for each node.
3. The start node is the one with out - in == 1. If no such node exists,
   all nodes are balanced (Eulerian circuit), so any node with an outgoing
   edge works as the start.
4. Run an iterative Hierholzer's algorithm: follow unused edges until stuck,
   then backtrack, appending nodes to the path as they are popped.
5. Reverse the path and convert consecutive nodes into pairs.
"""

from collections import defaultdict
class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        graph = defaultdict(list)
        degree = defaultdict(int) 

        for a, b in pairs:
            graph[a].append(b)
            degree[a] += 1
            degree[b] -= 1

        start = pairs[0][0]
        for node, d in degree.items():
            if d == 1:
                start = node
                break

        stack = [start]
        path = []
        while stack:
            node = stack[-1]
            if graph[node]:
                stack.append(graph[node].pop())
            else:
                path.append(stack.pop())

        path.reverse()
        return [[path[i], path[i + 1]] for i in range(len(path) - 1)]