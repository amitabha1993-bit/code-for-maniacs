"""Tests for 399 Margin vs Markup Pricing Calculator."""
import unittest

from pricing_margin_markup_calculator import price_from_markup, price_from_margin
class T(unittest.TestCase):
    def test_markup(self):
        r = price_from_markup(100, 25); self.assertEqual(r["price"], 125.0); self.assertEqual(r["margin_pct"], 20.0)
    def test_margin(self):
        r = price_from_margin(100, 20); self.assertEqual(r["price"], 125.0); self.assertEqual(r["markup_pct"], 25.0)
        with self.assertRaises(ValueError): price_from_margin(100, 100)


if __name__ == "__main__":
    unittest.main()
