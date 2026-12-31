"""Tests for 398 Reorder Point Calculator."""
import unittest

from reorder_point_calculator import reorder_point
class T(unittest.TestCase):
    def test_needs_reorder(self):
        r = reorder_point(20, 7, safety_stock=40, on_hand=100)
        self.assertEqual(r["reorder_point"], 180.0); self.assertTrue(r["needs_reorder"])
        self.assertEqual(r["suggested_order_qty"], 540)
    def test_well_stocked(self):
        self.assertFalse(reorder_point(20, 7, 40, on_hand=1000)["needs_reorder"])


if __name__ == "__main__":
    unittest.main()
