"""Tests for 371 SWP Withdrawal Planner."""
import unittest

from swp_withdrawal_planner import swp_plan
class T(unittest.TestCase):
    def test_sustainable(self):
        r = swp_plan(10000000, 50000, 10, 10); self.assertTrue(r["sustainable"]); self.assertGreater(r["ending_balance"], 0)
    def test_depletes(self):
        r = swp_plan(100000, 20000, 0, 5)
        self.assertEqual(r["depleted_in_month"], 5); self.assertEqual(r["total_withdrawn"], 100000.0)


if __name__ == "__main__":
    unittest.main()
