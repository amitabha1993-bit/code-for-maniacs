"""Tests for 392 Economic Order Quantity (EOQ)."""
import unittest

from economic_order_quantity import eoq
class T(unittest.TestCase):
    def test_eoq(self):
        r = eoq(10000, 500, 20)  # sqrt(500000)=707.11
        self.assertAlmostEqual(r["eoq"], 707.11, places=2)
        self.assertAlmostEqual(r["total_relevant_cost"], 14142.14, delta=1)
    def test_invalid(self):
        with self.assertRaises(ValueError): eoq(0, 500, 20)


if __name__ == "__main__":
    unittest.main()
