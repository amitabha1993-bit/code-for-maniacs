"""Tests for 354 Income Tax Old Regime Estimator."""
import unittest

from income_tax_old_regime_estimator import old_regime_tax
class T(unittest.TestCase):
    def test_with_deductions(self):
        r = old_regime_tax(1200000, 200000)  # taxable 10L: 12500+100000=112500+4%
        self.assertEqual(r["total_with_cess"], 117000.0)
    def test_rebate(self): self.assertEqual(old_regime_tax(500000)["total_with_cess"], 0.0)


if __name__ == "__main__":
    unittest.main()
