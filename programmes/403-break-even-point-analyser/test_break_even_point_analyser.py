"""Tests for 403 Break-Even Point Analyser."""
import unittest

from break_even_point_analyser import break_even
class T(unittest.TestCase):
    def test_break_even(self):
        r = break_even(100000, 500, 300, planned_units=800)
        self.assertEqual(r["break_even_units"], 500.0); self.assertEqual(r["profit_at_planned"], 60000.0)
        self.assertEqual(r["margin_of_safety_pct"], 37.5)
    def test_no_contribution(self):
        with self.assertRaises(ValueError): break_even(1000, 100, 100)


if __name__ == "__main__":
    unittest.main()
