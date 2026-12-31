"""Tests for 402 MRP to Wholesale Price Builder."""
import unittest

from mrp_to_wholesale_price_builder import price_chain
class T(unittest.TestCase):
    def test_chain(self):
        r = price_chain(1000, 20, 10, 18)  # 1000->800->720; base 720/1.18
        self.assertEqual(r["retailer_buy_price"], 800.0)
        self.assertEqual(r["distributor_buy_price"], 720.0)
        self.assertAlmostEqual(r["ex_factory_base_ex_gst"], 610.17, places=2)
    def test_no_margins(self):
        self.assertEqual(price_chain(118, 0, 0, 18)["ex_factory_base_ex_gst"], 100.0)


if __name__ == "__main__":
    unittest.main()
