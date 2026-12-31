"""Tests for 357 Capital Gains Tax Estimator."""
import unittest

from capital_gains_tax_estimator import capital_gains_tax
class T(unittest.TestCase):
    def test_equity_ltcg(self):
        r = capital_gains_tax(225000, "equity", 18); self.assertEqual(r["tax"], 12500.0)
    def test_stcg_and_loss(self):
        self.assertEqual(capital_gains_tax(100000,"equity",6)["tax"], 20000.0)
        self.assertEqual(capital_gains_tax(-50000,"equity",18)["loss_to_carry_forward"], 50000.0)


if __name__ == "__main__":
    unittest.main()
