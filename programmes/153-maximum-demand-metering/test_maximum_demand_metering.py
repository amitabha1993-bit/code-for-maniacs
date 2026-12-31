"""Tests for Maximum Demand & Billing Demand."""
import unittest
from maximum_demand_metering import *  # noqa: F401,F403


class TestMaximumDemandMetering(unittest.TestCase):
    def test_main(self):
        r=billing_demand(100,200,rate=100); self.assertEqual(r['billing_demand_kva'],150.0)

    def test_edge(self):
        self.assertGreater(billing_demand(600,500)['excess_kva'],0)


if __name__ == "__main__":
    unittest.main()
