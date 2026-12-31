"""Tests for 349 TDS Threshold Checker."""
import unittest

from tds_threshold_checker import tds_applicable
class T(unittest.TestCase):
    def test_single(self): self.assertTrue(tds_applicable("194C", 40000)["applicable"])
    def test_cumulative_crossing(self):
        self.assertFalse(tds_applicable("194C", 20000, 70000)["applicable"])
        self.assertTrue(tds_applicable("194C", 20000, 90000)["applicable"])


if __name__ == "__main__":
    unittest.main()
