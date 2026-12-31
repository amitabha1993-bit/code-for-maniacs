"""Tests for 337 GST Split Calculator (CGST/SGST vs IGST)."""
import unittest

from gst_split_calculator import gst_split
class T(unittest.TestCase):
    def test_intra(self):
        r = gst_split(10000, 18, True)
        self.assertEqual((r["cgst"], r["sgst"], r["igst"], r["total"]), (900.0, 900.0, 0.0, 11800.0))
    def test_inter_and_odd_paise(self):
        self.assertEqual(gst_split(10000, 18, False)["igst"], 1800.0)
        r = gst_split(101, 5, True); self.assertEqual(round(r["cgst"]+r["sgst"],2), r["total_tax"])
    def test_invalid(self):
        with self.assertRaises(ValueError): gst_split(-1, 18)


if __name__ == "__main__":
    unittest.main()
