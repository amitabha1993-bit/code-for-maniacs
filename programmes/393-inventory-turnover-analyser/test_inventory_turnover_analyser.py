"""Tests for 393 Inventory Turnover Analyser."""
import unittest

from inventory_turnover_analyser import inventory_turnover
class T(unittest.TestCase):
    def test_turnover(self):
        r = inventory_turnover(1200000, 200000, 300000)
        self.assertEqual(r["turnover_ratio"], 6.0); self.assertAlmostEqual(r["days_on_hand"], 60.8, places=1)
        self.assertEqual(r["gmroi"], 1.5)
    def test_invalid(self):
        with self.assertRaises(ValueError): inventory_turnover(100, 0)


if __name__ == "__main__":
    unittest.main()
