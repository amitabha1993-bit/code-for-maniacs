"""Tests for Solar Net Metering Bill Calculator."""
import unittest
from solar_net_metering_bill import *  # noqa: F401,F403


class TestSolarNetMeteringBill(unittest.TestCase):
    def test_main(self):
        r=net_meter_bill(100,150,rate=10,fixed=0,duty_percent=0); self.assertEqual(r['banked_forward_kwh'],50)

    def test_edge(self):
        self.assertEqual(net_meter_bill(200,0,rate=10,fixed=100,duty_percent=0)['total_bill'],2100.0)


if __name__ == "__main__":
    unittest.main()
