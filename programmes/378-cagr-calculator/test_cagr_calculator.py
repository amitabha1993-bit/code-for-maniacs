"""Tests for 378 CAGR Calculator."""
import unittest

from cagr_calculator import cagr
class T(unittest.TestCase):
    def test_double_in_5(self):
        r = cagr(100000, 200000, 5); self.assertAlmostEqual(r["cagr_pct"], 14.87, places=2)
        self.assertAlmostEqual(r["doubling_years"], 5.0, places=2)
    def test_loss(self): self.assertLess(cagr(100, 50, 2)["cagr_pct"], 0)


if __name__ == "__main__":
    unittest.main()
