"""Tests for 340 GST Input Tax Credit Eligibility Checker."""
import unittest

from gst_itc_eligibility_checker import eligible_itc
class T(unittest.TestCase):
    def test_full(self): self.assertEqual(eligible_itc(18000)["eligible_itc"], 18000.0)
    def test_blocked_and_apportioned(self):
        r = eligible_itc(10000, blocked_pct=20, taxable_use_pct=75)
        self.assertEqual(r["eligible_itc"], 6000.0); self.assertEqual(r["ineligible"], 4000.0)


if __name__ == "__main__":
    unittest.main()
