"""Tests for 381 Invoice Late Payment Interest Calculator."""
import unittest

from invoice_late_payment_interest import late_payment_interest
class T(unittest.TestCase):
    def test_interest(self):
        r = late_payment_interest(100000, 73, 18); self.assertEqual(r["interest"], 3600.0)
    def test_grace(self):
        self.assertEqual(late_payment_interest(100000, 10, 18, grace_days=15)["interest"], 0.0)


if __name__ == "__main__":
    unittest.main()
