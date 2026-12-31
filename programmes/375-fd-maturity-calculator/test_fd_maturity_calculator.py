"""Tests for 375 Fixed Deposit Maturity Calculator."""
import unittest

from fd_maturity_calculator import fd_maturity
class T(unittest.TestCase):
    def test_fd(self):
        r = fd_maturity(100000, 8, 5); self.assertAlmostEqual(r["maturity"], 148594.74, delta=1)
        self.assertGreater(r["tds_illustrative"], 0)
    def test_small_no_tds(self): self.assertEqual(fd_maturity(10000, 6, 1)["tds_illustrative"], 0.0)


if __name__ == "__main__":
    unittest.main()
