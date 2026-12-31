"""Tests for 353 Income Tax New Regime Estimator."""
import unittest

from income_tax_new_regime_estimator import new_regime_tax
class T(unittest.TestCase):
    def test_rebate(self): self.assertEqual(new_regime_tax(700000)["total_with_cess"], 0.0)
    def test_higher(self):
        r = new_regime_tax(1500000)  # 20000+30000+30000+60000=140000 +4%
        self.assertEqual(r["total_with_cess"], 145600.0)


if __name__ == "__main__":
    unittest.main()
