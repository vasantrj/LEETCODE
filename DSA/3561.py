"""
Problem: Resulting String After Adjacent Removals
LeetCode ID: 3561
Pattern: Stack / String Simulation
Difficulty: Medium
Time Complexity: O(n)
Space Complexity: O(n)

Approach:
1. Repeatedly removing the leftmost adjacent pair that is consecutive in the
   alphabet (with 'a' and 'z' also counting as consecutive) can be simulated
   in a single left-to-right pass using a stack.
2. The stack always holds a fully reduced prefix of the string.
3. For each character, compare it with the top of the stack. If their
   alphabet distance is 1 or 25 (the wrap-around case), pop the top and
   discard the current character.
4. Otherwise, push the current character onto the stack.
5. Join the stack to form the resulting string.
"""

class Solution:
    def resultingString(self, s: str) -> str:
        stack = []
        for ch in s:
            if stack:
                d = abs(ord(ch) - ord(stack[-1]))
                if d == 1 or d == 25:
                    stack.pop()
                    continue
            stack.append(ch)
        return "".join(stack)
    