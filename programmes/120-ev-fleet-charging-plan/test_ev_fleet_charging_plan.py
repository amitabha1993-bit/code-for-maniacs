"""Tests for EV Fleet Charging Planner."""
import unittest
from ev_fleet_charging_plan import *  # noqa: F401,F403


class TestEvFleetChargingPlan(unittest.TestCase):
    def test_main(self):
        r=fleet_plan([22,22],22,2); self.assertEqual(r['finish_hours'],1.0)

    def test_edge(self):
        with self.assertRaises(ValueError): fleet_plan([],22,2)


if __name__ == "__main__":
    unittest.main()
