"""
Problem: Binary Tree Paths
LeetCode ID: 257
Pattern: Binary Tree / DFS (Backtracking)
Difficulty: Easy
Time Complexity: O(n * h)
Space Complexity: O(h)

Approach:
1. Every root-to-leaf path must be collected, formatted as "a->b->c".
2. Traverse the tree with DFS, carrying the current path as a string.
3. At each node, append its value to the path.
4. If the node is a leaf (no left and no right child), the path is complete,
   so add it to the result.
5. Otherwise, append "->" and recurse into the left and right children.
6. Strings are immutable in Python, so each call gets its own copy of the
   path and no explicit backtracking is needed.
7. Space is O(h) for the recursion stack, excluding the output.
"""

class Solution:
    def binaryTreePaths(self, root: TreeNode | None) -> list[str]:
        res = []

        def dfs(node, path):
            if not node:
                return
            path += str(node.val)
            if not node.left and not node.right:
                res.append(path)
                return
            path += "->"
            dfs(node.left, path)
            dfs(node.right, path)

        dfs(root, "")
        return res