"""Tests for 355 Tax Regime Comparator (Old vs New)."""
import unittest

from tax_regime_comparator import compare_regimes
class T(unittest.TestCase):
    def test_new_wins_no_deductions(self):
        self.assertEqual(compare_regimes(1200000, 0)["better"], "new")
    def test_old_wins_big_deductions(self):
        r = compare_regimes(1200000, 500000); self.assertEqual(r["better"], "old"); self.assertGreater(r["saving"], 0)


if __name__ == "__main__":
    unittest.main()
