"""Tests for Preventive Maintenance Schedule Planner."""
import unittest
from maintenance_schedule_planner import *  # noqa: F401,F403


class TestMaintenanceSchedulePlanner(unittest.TestCase):
    def test_main(self):
        from datetime import date; r=maintenance_plan([('A','2026-01-01',30)],today=date(2026,1,15)); self.assertEqual(r['plan'][0]['days_left'],16)

    def test_edge(self):
        with self.assertRaises(ValueError): maintenance_plan([])


if __name__ == "__main__":
    unittest.main()
