"""
Problem: Apply Discount Every n Orders
LeetCode ID: 1357
Pattern: Design / Hash Map
Difficulty: Medium
Time Complexity: O(m) for initialization, O(k) per getBill call
Space Complexity: O(m)

Approach:
1. Store a price lookup (product ID -> price) in a hash map for O(1) access.
2. Keep a running counter of customers served so far.
3. For each bill, increment the counter and sum price * amount over all items.
4. If the counter is a multiple of n, apply the discount using
   total * (100 - discount) / 100.
5. Return the resulting total as a float.

Where m is the number of products and k is the number of items in a bill.
"""

class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount = discount
        self.price_map = dict(zip(products, prices))
        self.count = 0

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.count += 1
        total = 0
        for p, a in zip(product, amount):
            total += self.price_map[p] * a
        if self.count % self.n == 0:
            total = total * (100 - self.discount) / 100
        return total