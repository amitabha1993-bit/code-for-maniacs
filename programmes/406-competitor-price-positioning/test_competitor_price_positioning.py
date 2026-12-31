"""Tests for 406 Competitor Price Positioning."""
import unittest

from competitor_price_positioning import price_positioning
class T(unittest.TestCase):
    def test_premium(self):
        r = price_positioning(1200, [900,1000,1100])
        self.assertEqual(r["positioning"], "premium"); self.assertEqual(r["vs_median_pct"], 20.0)
    def test_budget(self):
        self.assertEqual(price_positioning(800, [900,1000,1100])["positioning"], "budget")


if __name__ == "__main__":
    unittest.main()
