"""Tests for 376 Recurring Deposit Maturity Calculator."""
import unittest

from rd_maturity_calculator import rd_maturity
class T(unittest.TestCase):
    def test_rd(self):
        r = rd_maturity(10000, 7, 60); self.assertEqual(r["invested"], 600000); self.assertGreater(r["interest"], 0)
    def test_zero_rate(self): self.assertEqual(rd_maturity(5000, 0, 12)["maturity"], 60000.0)


if __name__ == "__main__":
    unittest.main()
