"""Tests for Prepaid Meter Recharge Estimator."""
import unittest
from prepaid_meter_recharge_estimator import *  # noqa: F401,F403


class TestPrepaidMeterRechargeEstimator(unittest.TestCase):
    def test_main(self):
        r=prepaid(1060,rate=10,fixed_deduction=60,duty_percent=0,daily_kwh=10); self.assertEqual(r['units_kwh'],100.0)

    def test_edge(self):
        with self.assertRaises(ValueError): prepaid(50)


if __name__ == "__main__":
    unittest.main()
