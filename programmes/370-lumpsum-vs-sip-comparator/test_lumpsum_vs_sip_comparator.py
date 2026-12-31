"""Tests for 370 Lumpsum vs SIP Comparator."""
import unittest

from lumpsum_vs_sip_comparator import compare_lumpsum_sip
class T(unittest.TestCase):
    def test_lumpsum_wins_positive_return(self):
        r = compare_lumpsum_sip(1200000, 12, 10)
        self.assertEqual(r["better"], "lumpsum"); self.assertGreater(r["difference"], 0)
    def test_zero_return_equal(self):
        self.assertEqual(compare_lumpsum_sip(120000, 0, 1)["difference"], 0.0)


if __name__ == "__main__":
    unittest.main()
