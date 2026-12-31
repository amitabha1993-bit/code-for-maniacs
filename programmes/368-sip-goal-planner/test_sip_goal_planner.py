"""Tests for 368 SIP Goal Planner."""
import unittest

from sip_goal_planner import required_sip
class T(unittest.TestCase):
    def test_goal(self):
        r = required_sip(10000000, 12, 15); self.assertAlmostEqual(r["required_monthly_sip"], 20017, delta=5)
    def test_existing_covers(self):
        self.assertEqual(required_sip(100000, 12, 10, 500000)["required_monthly_sip"], 0.0)


if __name__ == "__main__":
    unittest.main()
