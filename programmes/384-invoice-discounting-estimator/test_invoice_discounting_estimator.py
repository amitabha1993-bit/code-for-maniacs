"""Tests for 384 Invoice Discounting (Factoring) Estimator."""
import unittest

from invoice_discounting_estimator import invoice_discounting
class T(unittest.TestCase):
    def test_proceeds(self):
        r = invoice_discounting(100000, 90, 12)
        self.assertEqual(r["advance"], 90000.0); self.assertLess(r["net_proceeds_now"], 90000)
    def test_zero_days(self):
        self.assertEqual(invoice_discounting(100000, 0, 12, fee_pct=0)["net_proceeds_now"], 90000.0)


if __name__ == "__main__":
    unittest.main()
