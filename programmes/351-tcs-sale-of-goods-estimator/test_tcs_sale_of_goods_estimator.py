"""Tests for 351 TCS on Sale of Goods Estimator."""
import unittest

from tcs_sale_of_goods_estimator import tcs_estimate
class T(unittest.TestCase):
    def test_above(self): self.assertEqual(tcs_estimate(6000000)["tcs"], 1000.0)
    def test_below_and_no_pan(self):
        self.assertEqual(tcs_estimate(4000000)["tcs"], 0.0)
        self.assertEqual(tcs_estimate(6000000, pan_available=False)["tcs"], 10000.0)


if __name__ == "__main__":
    unittest.main()
