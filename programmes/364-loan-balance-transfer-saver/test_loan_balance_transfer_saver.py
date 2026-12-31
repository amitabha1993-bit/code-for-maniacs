"""Tests for 364 Loan Balance Transfer Saver."""
import unittest

from loan_balance_transfer_saver import balance_transfer
class T(unittest.TestCase):
    def test_worth_it(self):
        r = balance_transfer(2000000, 10, 8.5, 180, 10000)
        self.assertTrue(r["worth_it"]); self.assertLess(r["new_emi"], r["old_emi"])
    def test_fee_eats_saving(self):
        self.assertFalse(balance_transfer(200000, 10, 9.9, 24, 50000)["worth_it"])


if __name__ == "__main__":
    unittest.main()
