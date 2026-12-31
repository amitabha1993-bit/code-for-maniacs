"""Tests for 342 GST Composition Scheme Tax Estimator."""
import unittest

from gst_composition_tax_estimator import composition_tax
class T(unittest.TestCase):
    def test_trader(self):
        r = composition_tax(1000000, "trader"); self.assertEqual(r["tax"], 10000.0); self.assertTrue(r["eligible"])
    def test_service_ceiling(self):
        self.assertFalse(composition_tax(6000000, "service")["eligible"])
        with self.assertRaises(ValueError): composition_tax(1, "mining")


if __name__ == "__main__":
    unittest.main()
