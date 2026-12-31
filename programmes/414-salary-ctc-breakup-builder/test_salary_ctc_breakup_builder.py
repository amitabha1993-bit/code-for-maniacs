"""Tests for 414 Salary CTC Breakup Builder."""
import unittest

from salary_ctc_breakup_builder import ctc_breakup
class T(unittest.TestCase):
    def test_breakup_sums_to_ctc(self):
        r = ctc_breakup(1200000)
        total = r["basic_annual"]+r["hra_annual"]+r["employer_pf_annual"]+r["gratuity_accrual"]+r["special_allowance_annual"]
        self.assertAlmostEqual(total, 1200000, delta=1)
        self.assertEqual(r["basic_annual"], 480000.0)
    def test_monthly_gross_below_ctc_monthly(self):
        self.assertLess(ctc_breakup(1200000)["approx_monthly_gross"], 100000)


if __name__ == "__main__":
    unittest.main()
