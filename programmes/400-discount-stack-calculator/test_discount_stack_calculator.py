"""Tests for 400 Stacked Discount Calculator."""
import unittest

from discount_stack_calculator import stacked_discount
class T(unittest.TestCase):
    def test_stack(self):
        r = stacked_discount(1000, [10, 10])  # not 20%: 1000->900->810
        self.assertEqual(r["final_price"], 810.0); self.assertEqual(r["effective_discount_pct"], 19.0)
    def test_no_discount(self):
        self.assertEqual(stacked_discount(500, [])["final_price"], 500.0)


if __name__ == "__main__":
    unittest.main()
