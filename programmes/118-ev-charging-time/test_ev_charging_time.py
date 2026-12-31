"""Tests for EV Charging Time Calculator."""
import unittest
from ev_charging_time import *  # noqa: F401,F403


class TestEvChargingTime(unittest.TestCase):
    def test_main(self):
        r=charging_time(50,0,100,50,efficiency=1.0); self.assertAlmostEqual(r['energy_needed_kwh'],50.0)

    def test_edge(self):
        with self.assertRaises(ValueError): charging_time(60,80,20,7)


if __name__ == "__main__":
    unittest.main()
