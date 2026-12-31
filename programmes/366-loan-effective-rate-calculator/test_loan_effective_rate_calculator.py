"""Tests for 366 Loan Effective Rate Calculator (with fees)."""
import unittest

from loan_effective_rate_calculator import effective_rate
class T(unittest.TestCase):
    def test_fee_raises_cost(self):
        plain = effective_rate(500000, 12, 36, 0)["effective_annual_pct"]
        with_fee = effective_rate(500000, 12, 36, 10000)["effective_annual_pct"]
        self.assertGreater(with_fee, plain); self.assertAlmostEqual(plain, 12.68, delta=0.05)
    def test_bad_fee(self):
        with self.assertRaises(ValueError): effective_rate(1000, 12, 12, 1000)


if __name__ == "__main__":
    unittest.main()
