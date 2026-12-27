"""
Problem: Min Stack
LeetCode ID: 155
Pattern: Stack / Design
Difficulty: Medium
Time Complexity: O(1) per operation (amortized for push)
Space Complexity: O(n)

Approach:
1. Store each element as a pair: (value, minimum so far).
2. When pushing, compare the new value with the current minimum
   and store the smaller one alongside the value.
3. When popping, remove the top pair, which automatically
   restores the previous minimum.
4. Return the top value or current minimum directly from
   the last pair in the stack.
"""

class MinStack:
    def __init__(self):
        self.stack = []

    def push(self, value: int) -> None:
        current_min = min(value, self.stack[-1][1]) if self.stack else value
        self.stack.append((value, current_min))

    def pop(self) -> None:
        self.stack.pop()

    def top(self) -> int:
        return self.stack[-1][0]

    def getMin(self) -> int:
        return self.stack[-1][1]
    