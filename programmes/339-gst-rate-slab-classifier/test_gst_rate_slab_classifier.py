"""Tests for 339 GST Rate Slab Classifier."""
import unittest

from gst_rate_slab_classifier import gst_slab_info
class T(unittest.TestCase):
    def test_valid(self):
        self.assertTrue(gst_slab_info(18)["valid"]); self.assertEqual(gst_slab_info(0)["band"], "exempt/nil")
    def test_invalid_nearest(self):
        r = gst_slab_info(17); self.assertFalse(r["valid"]); self.assertEqual(r["nearest_slab"], 18)


if __name__ == "__main__":
    unittest.main()
