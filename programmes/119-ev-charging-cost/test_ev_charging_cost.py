"""Tests for EV Charging Cost & Running Cost."""
import unittest
from ev_charging_cost import *  # noqa: F401,F403


class TestEvChargingCost(unittest.TestCase):
    def test_main(self):
        self.assertEqual(ev_cost(10,10,100)['charge_cost'],100.0)

    def test_edge(self):
        self.assertGreater(ev_cost(40,9,300)['saving_per_km'],0)


if __name__ == "__main__":
    unittest.main()
