"""Tests for 365 Home Loan Tax Benefit Estimator."""
import unittest

from home_loan_tax_benefit_estimator import home_loan_benefit
class T(unittest.TestCase):
    def test_caps_apply(self):
        r = home_loan_benefit(300000, 400000, 30)
        self.assertEqual(r["total_deduction"], 350000); self.assertEqual(r["tax_saved"], 105000.0)
    def test_below_caps(self):
        self.assertEqual(home_loan_benefit(100000, 100000, 20)["tax_saved"], 40000.0)


if __name__ == "__main__":
    unittest.main()
