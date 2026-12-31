"""Tests for 411 Statutory Bonus Estimator."""
import unittest

from bonus_act_estimator import bonus_estimate
class T(unittest.TestCase):
    def test_minimum_bonus(self):
        r = bonus_estimate(15000); self.assertEqual(r["calculation_base"], 84000)
        self.assertAlmostEqual(r["bonus"], 6997.2, places=2)
    def test_ineligible_and_rate_range(self):
        self.assertEqual(bonus_estimate(30000)["bonus"], 0.0)
        with self.assertRaises(ValueError): bonus_estimate(15000, 25)


if __name__ == "__main__":
    unittest.main()
