"""Tests for 341 GST Late Fee Estimator."""
import unittest

from gst_late_fee_estimator import gst_late_fee
class T(unittest.TestCase):
    def test_fee_and_cap(self):
        self.assertEqual(gst_late_fee(10)["late_fee"], 500.0)
        self.assertEqual(gst_late_fee(1000)["late_fee"], 5000.0)
    def test_nil_and_interest(self):
        self.assertEqual(gst_late_fee(10, True)["late_fee"], 200.0)
        self.assertAlmostEqual(gst_late_fee(365, tax_due=100000)["interest"], 18000.0)


if __name__ == "__main__":
    unittest.main()
