"""Tests for 391 Safety Stock Calculator."""
import unittest

from safety_stock_calculator import safety_stock
class T(unittest.TestCase):
    def test_calc(self):
        r = safety_stock(50, 10, 9, 95)  # 1.65*10*3=49.5 ; ROP 450+49.5
        self.assertEqual(r["safety_stock"], 49.5); self.assertEqual(r["reorder_point"], 499.5)
    def test_bad_service_level(self):
        with self.assertRaises(ValueError): safety_stock(50, 10, 9, 80)


if __name__ == "__main__":
    unittest.main()
