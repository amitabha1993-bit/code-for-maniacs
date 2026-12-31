"""Tests for 344 GST E-Way Bill Requirement Checker."""
import unittest

from gst_eway_bill_checker import eway_bill
class T(unittest.TestCase):
    def test_required(self):
        r = eway_bill(100000, 450); self.assertTrue(r["required"]); self.assertEqual(r["validity_days"], 3)
    def test_not_required(self):
        self.assertFalse(eway_bill(50000, 100)["required"])


if __name__ == "__main__":
    unittest.main()
