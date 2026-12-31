"""Tests for 405 Price Elasticity Estimator."""
import unittest

from price_elasticity_estimator import price_elasticity
class T(unittest.TestCase):
    def test_elastic(self):
        r = price_elasticity(100, 1000, 110, 800)
        self.assertLess(r["elasticity"], -1); self.assertEqual(r["classification"], "elastic")
    def test_inelastic(self):
        r = price_elasticity(100, 1000, 110, 980)
        self.assertEqual(r["classification"], "inelastic"); self.assertGreater(r["new_revenue"], r["old_revenue"])


if __name__ == "__main__":
    unittest.main()
