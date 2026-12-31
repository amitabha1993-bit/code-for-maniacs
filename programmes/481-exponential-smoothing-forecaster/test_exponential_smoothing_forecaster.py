"""Tests for Exponential Smoothing Forecaster."""
import unittest
from exponential_smoothing_forecaster import *  # noqa: F401,F403


class TestHW(unittest.TestCase):
    def test_seasonal_pattern_forecast(self):
        data=[10,20,15,25]*5
        out=holt_winters(data,season_length=4,steps=4)
        f=out["forecast"]
        self.assertEqual(len(f),4)
        self.assertLess(f[0],f[1])  # low then high season
        self.assertGreater(f[3],f[2])
    def test_ses_and_fit_alpha(self):
        self.assertAlmostEqual(simple_exponential_smoothing([10,10,10])[0],10.0)
        self.assertIn(fit_alpha([1,2,3,4,5]),[i/10 for i in range(1,10)])


if __name__=="__main__":
    unittest.main()
