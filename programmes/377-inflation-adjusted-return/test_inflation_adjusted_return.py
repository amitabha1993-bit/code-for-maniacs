"""Tests for 377 Inflation-Adjusted (Real) Return Calculator."""
import unittest

from inflation_adjusted_return import real_return
class T(unittest.TestCase):
    def test_real(self):
        r = real_return(12, 6, 10); self.assertAlmostEqual(r["real_return_pct"], 5.66, places=2)
        self.assertAlmostEqual(r["future_cost"], 179084.77, delta=1)
    def test_negative_real(self): self.assertLess(real_return(5, 7)["real_return_pct"], 0)


if __name__ == "__main__":
    unittest.main()
