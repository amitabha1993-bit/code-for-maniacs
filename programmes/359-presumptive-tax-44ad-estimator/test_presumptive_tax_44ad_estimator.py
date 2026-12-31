"""Tests for 359 Presumptive Taxation (44AD-style) Estimator."""
import unittest

from presumptive_tax_44ad_estimator import presumptive_profit
class T(unittest.TestCase):
    def test_mixed(self):
        r = presumptive_profit(800000, 200000); self.assertEqual(r["presumptive_profit"], 64000.0)
    def test_ceiling(self): self.assertFalse(presumptive_profit(21000000, 0)["eligible"])


if __name__ == "__main__":
    unittest.main()
