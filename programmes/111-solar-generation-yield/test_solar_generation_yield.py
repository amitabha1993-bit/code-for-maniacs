"""Tests for Solar Generation Yield Estimator."""
import unittest
from solar_generation_yield import *  # noqa: F401,F403


class TestSolarGenerationYield(unittest.TestCase):
    def test_main(self):
        self.assertAlmostEqual(generation(1,5,1.0)['daily_kwh'],5.0)

    def test_edge(self):
        with self.assertRaises(ValueError): generation(5,4.5,1.5)


if __name__ == "__main__":
    unittest.main()
