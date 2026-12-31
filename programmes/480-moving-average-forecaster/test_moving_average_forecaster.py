"""Tests for Moving Average Forecaster."""
import unittest
from moving_average_forecaster import *  # noqa: F401,F403


class TestMA(unittest.TestCase):
    def test_sma(self):
        self.assertEqual(simple_moving_average([1,2,3,4,5],3),[2.0,3.0,4.0])
    def test_wma_and_ema(self):
        self.assertAlmostEqual(weighted_moving_average([10,20],[1,3])[0],17.5)
        ema=exponential_moving_average([10,20],alpha=0.5)
        self.assertEqual(ema,[10.0,15.0])
    def test_forecast_constant(self):
        self.assertEqual(forecast_sma([5,5,5],2,3),[5.0,5.0,5.0])


if __name__=="__main__":
    unittest.main()
