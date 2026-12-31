"""Tests for 338 GST-Inclusive Price Extractor."""
import unittest

from gst_inclusive_price_extractor import extract_gst
class T(unittest.TestCase):
    def test_extract(self):
        self.assertEqual(extract_gst(1180, 18), {"inclusive":1180.0,"base":1000.0,"tax":180.0,"rate_pct":18})
    def test_zero_rate(self):
        self.assertEqual(extract_gst(500, 0)["tax"], 0.0)


if __name__ == "__main__":
    unittest.main()
