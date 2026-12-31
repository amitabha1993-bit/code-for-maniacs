"""Tests for 372 PPF Maturity Estimator."""
import unittest

from ppf_maturity_estimator import ppf_maturity
class T(unittest.TestCase):
    def test_ppf(self):
        r = ppf_maturity(150000); self.assertEqual(r["invested"], 2250000)
        self.assertAlmostEqual(r["maturity"], 4068209, delta=50)
    def test_zero_rate(self): self.assertEqual(ppf_maturity(100000, 0, 15)["maturity"], 1500000.0)


if __name__ == "__main__":
    unittest.main()
