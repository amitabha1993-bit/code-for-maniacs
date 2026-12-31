"""Tests for Connected Load & Demand Calculator."""
import unittest
from connected_load_demand import *  # noqa: F401,F403


class TestConnectedLoadDemand(unittest.TestCase):
    def test_main(self):
        r=demand([('Lights',10,100,1.0)]); self.assertEqual(r['demand_kw'],1.0)

    def test_edge(self):
        with self.assertRaises(ValueError): demand([('x',1,100,2)])


if __name__ == "__main__":
    unittest.main()
