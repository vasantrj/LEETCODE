"""
Problem: Reverse Linked List II
LeetCode ID: 92
Pattern: Linked List / In-Place Reversal
Difficulty: Medium
Time Complexity: O(n)
Space Complexity: O(1)

Approach:
1. Use a dummy node before head so that reversing from position 1
   needs no special case.
2. Move a pointer `prev` to the node just before position `left`.
3. Let `cur` be the first node of the sublist (position `left`).
   It will end up as the tail of the reversed section.
4. Repeat (right - left) times: take the node after `cur` and
   move it to the front of the sublist (right after `prev`).
5. Return dummy.next.
"""


class Solution:
    def reverseBetween(self, head: ListNode | None, left: int, right: int) -> ListNode | None:
        dummy = ListNode(0, head)
        prev = dummy
        for _ in range(left - 1):
            prev = prev.next
        cur = prev.next
        for _ in range(right - left):
            nxt = cur.next
            cur.next = nxt.next
            nxt.next = prev.next
            prev.next = nxt
        return dummy.next

    