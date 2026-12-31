"""Tests for 347 TDS on Salary Estimator."""
import unittest

from tds_on_salary_estimator import tds_on_salary
class T(unittest.TestCase):
    def test_below_threshold(self): self.assertEqual(tds_on_salary(300000)["annual_tax"], 0.0)
    def test_mid_income(self):
        r = tds_on_salary(1200000)  # tax 20000+30000+30000=80000, +4%
        self.assertEqual(r["annual_tax"], 83200.0); self.assertAlmostEqual(r["monthly_tds"], 6933.33, places=2)


if __name__ == "__main__":
    unittest.main()
