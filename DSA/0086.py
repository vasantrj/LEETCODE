"""
Problem: Partition List
LeetCode ID: 86
Pattern: Linked List / Two Pointers
Difficulty: Medium
Time Complexity: O(n)
Space Complexity: O(1)

Approach:
1. Create two dummy nodes: one for values less than x, one for the rest.
2. Traverse the original list once.
3. Append each node to the matching list, preserving relative order.
4. Terminate the second list with None to avoid a cycle.
5. Connect the first list to the second and return the new head.
"""


class Solution:
    def partition(self, head: ListNode | None, x: int) -> ListNode | None:
        small = small_tail = ListNode()
        large = large_tail = ListNode()
        while head:
            if head.val < x:
                small_tail.next = head
                small_tail = head
            else:
                large_tail.next = head
                large_tail = head
            head = head.next
        large_tail.next = None
        small_tail.next = large.next
        return small.next