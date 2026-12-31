"""Tests for Daylight Factor Estimator."""
import unittest
from daylight_factor_estimator import *  # noqa: F401,F403


class TestDaylightFactorEstimator(unittest.TestCase):
    def test_main(self):
        self.assertGreater(daylight_factor(10,20)['daylight_factor_percent'], daylight_factor(2,20)['daylight_factor_percent'])

    def test_edge(self):
        with self.assertRaises(ValueError): daylight_factor(0,20)


if __name__ == "__main__":
    unittest.main()
