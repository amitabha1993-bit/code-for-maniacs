"""Tests for 356 HRA Exemption Calculator."""
import unittest

from hra_exemption_calculator import hra_exemption
class T(unittest.TestCase):
    def test_metro(self):
        r = hra_exemption(600000, 300000, 360000, True)  # min(300k,300k,300k)
        self.assertEqual(r["exempt"], 300000.0)
    def test_rent_limits(self):
        r = hra_exemption(600000, 300000, 240000, False)  # rent-60k=180k
        self.assertEqual(r["exempt"], 180000.0); self.assertEqual(r["limiting_factor"], "rent_minus_10pct_basic")


if __name__ == "__main__":
    unittest.main()
