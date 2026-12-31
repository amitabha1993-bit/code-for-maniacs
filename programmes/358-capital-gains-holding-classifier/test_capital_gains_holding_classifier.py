"""Tests for 358 Capital Gains Holding Period Classifier."""
import unittest

from capital_gains_holding_classifier import classify_holding
class T(unittest.TestCase):
    def test_long(self):
        self.assertEqual(classify_holding("equity","2023-01-01","2024-06-01")["classification"], "long_term")
    def test_short_and_bad_dates(self):
        self.assertEqual(classify_holding("property","2024-01-01","2024-12-01")["classification"], "short_term")
        with self.assertRaises(ValueError): classify_holding("equity","2024-06-01","2024-01-01")


if __name__ == "__main__":
    unittest.main()
