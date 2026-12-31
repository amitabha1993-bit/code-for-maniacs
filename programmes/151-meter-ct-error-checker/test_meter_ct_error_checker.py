"""Tests for Meter CT Error Checker."""
import unittest
from meter_ct_error_checker import *  # noqa: F401,F403


class TestMeterCtErrorChecker(unittest.TestCase):
    def test_main(self):
        r=metering_error(0,0,pf=1.0,meter_class=0.5); self.assertAlmostEqual(r['combined_error_percent'],0.5)

    def test_edge(self):
        with self.assertRaises(ValueError): metering_error(0.3,15,pf=2)


if __name__ == "__main__":
    unittest.main()
