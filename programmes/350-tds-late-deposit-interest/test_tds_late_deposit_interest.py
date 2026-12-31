"""Tests for 350 TDS Late Deposit Interest Calculator."""
import unittest

from tds_late_deposit_interest import tds_late_interest
class T(unittest.TestCase):
    def test_both_delays(self):
        r = tds_late_interest(100000, 2, 3)
        self.assertEqual((r["deduction_delay_interest"], r["deposit_delay_interest"]), (2000.0, 4500.0))
    def test_no_delay(self): self.assertEqual(tds_late_interest(5000)["total_payable"], 5000.0)


if __name__ == "__main__":
    unittest.main()
