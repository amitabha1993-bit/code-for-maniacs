"""Tests for 379 XIRR Calculator."""
import unittest

from xirr_calculator import xirr
class T(unittest.TestCase):
    def test_simple_year(self):
        r = xirr([("2023-01-01",-100000),("2024-01-01",112000)])
        self.assertAlmostEqual(r["xirr_pct"], 12.0, delta=0.1)
    def test_multiple_flows(self):
        r = xirr([("2023-01-01",-50000),("2023-07-01",-50000),("2024-01-01",115000)])
        self.assertGreater(r["xirr_pct"], 10)


if __name__ == "__main__":
    unittest.main()
