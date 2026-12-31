"""
Problem: Find Center of Star Graph
LeetCode ID: 1791
Pattern: Graph
Difficulty: Easy
Time Complexity: O(1)
Space Complexity: O(1)

Approach:
1. In a star graph, the center node is part of every edge.
2. Therefore, the first two edges must share the center node.
3. Take the two nodes, a and b, from the first edge.
4. If a is in the second edge, return a; otherwise, return b.
"""

class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        a, b = edges[0]
        return a if a in edges[1] else b
        