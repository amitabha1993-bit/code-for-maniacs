"""Tests for 362 EMI Prepayment Interest Saver."""
import unittest

from emi_prepayment_saver import prepayment_saving
class T(unittest.TestCase):
    def test_saves(self):
        r = prepayment_saving(1000000, 9, 120, 12, 200000)
        self.assertGreater(r["interest_saved"], 0); self.assertGreater(r["months_saved"], 0)
    def test_no_prepay_no_saving(self):
        self.assertEqual(prepayment_saving(500000, 10, 60, 12, 0)["interest_saved"], 0.0)


if __name__ == "__main__":
    unittest.main()
