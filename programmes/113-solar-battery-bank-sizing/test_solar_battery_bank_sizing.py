"""Tests for Solar Battery Bank Sizing."""
import unittest
from solar_battery_bank_sizing import *  # noqa: F401,F403


class TestSolarBatteryBankSizing(unittest.TestCase):
    def test_main(self):
        r=battery_bank(4.8,1,48,1.0,1.0); self.assertAlmostEqual(r['required_ah'],100.0)

    def test_edge(self):
        with self.assertRaises(ValueError): battery_bank(10,system_v=50)


if __name__ == "__main__":
    unittest.main()
