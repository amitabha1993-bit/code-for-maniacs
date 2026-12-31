"""Tests for 373 EPF Balance Projector."""
import unittest

from epf_balance_projector import epf_projection
class T(unittest.TestCase):
    def test_grows(self):
        r = epf_projection(30000, 20)
        self.assertGreater(r["projected_balance"], r["contributed"]); self.assertGreater(r["interest_earned"], 0)
    def test_no_interest_no_growth(self):
        r = epf_projection(10000, 1, 0, 0); self.assertAlmostEqual(r["projected_balance"], 18804.0, places=2)


if __name__ == "__main__":
    unittest.main()
