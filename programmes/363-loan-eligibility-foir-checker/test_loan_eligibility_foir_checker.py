"""Tests for 363 Loan Eligibility FOIR Checker."""
import unittest

from loan_eligibility_foir_checker import foir_check
class T(unittest.TestCase):
    def test_eligible(self):
        r = foir_check(100000, 20000, 25000); self.assertTrue(r["eligible"]); self.assertEqual(r["foir_pct"], 45.0)
    def test_over_limit(self):
        r = foir_check(100000, 40000, 20000); self.assertFalse(r["eligible"]); self.assertEqual(r["max_additional_emi"], 10000.0)


if __name__ == "__main__":
    unittest.main()
