"""Tests for 387 Payment Allocation Engine (FIFO)."""
import unittest

from payment_allocation_engine import allocate_payment
class T(unittest.TestCase):
    def test_fifo(self):
        inv = [{"id":"B","due_date":"2026-02-01","balance":5000},{"id":"A","due_date":"2026-01-01","balance":3000}]
        r = allocate_payment(inv, 4000)
        self.assertEqual(r["allocations"][0]["invoice"], "A")
        self.assertEqual(r["allocations"][1]["new_balance"], 4000.0)
    def test_advance_leftover(self):
        r = allocate_payment([{"id":"A","due_date":"2026-01-01","balance":1000}], 1500)
        self.assertEqual(r["unallocated_advance"], 500.0)


if __name__ == "__main__":
    unittest.main()
