"""Tests for Critical Spares Inventory Planner."""
import unittest
from spares_inventory_planner import *  # noqa: F401,F403


class TestSparesInventoryPlanner(unittest.TestCase):
    def test_main(self):
        r=spares_plan(30,30,'medium',current_stock=100); self.assertFalse(r['order_now'])

    def test_edge(self):
        self.assertTrue(spares_plan(30,30,'critical',current_stock=1)['order_now'])


if __name__ == "__main__":
    unittest.main()
