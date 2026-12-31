"""Tests for 388 Customer Credit Limit Checker."""
import unittest

from customer_credit_limit_checker import credit_check
class T(unittest.TestCase):
    def test_approved(self):
        r = credit_check(100000, 40000, 0, 50000); self.assertTrue(r["approved"]); self.assertEqual(r["headroom"], 60000.0)
    def test_overdue_blocks_and_limit(self):
        self.assertFalse(credit_check(100000, 10000, 5000, 10000)["approved"])
        self.assertEqual(credit_check(100000, 90000, 0, 20000)["reason"], "limit exceeded")


if __name__ == "__main__":
    unittest.main()
