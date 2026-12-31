"""Tests for Meter Multiplier Calculator."""
import unittest
from meter_multiplier_calculator import *  # noqa: F401,F403


class TestMeterMultiplierCalculator(unittest.TestCase):
    def test_main(self):
        self.assertEqual(meter_multiplier(100,5,415,415)['multiplying_factor'],20.0)

    def test_edge(self):
        with self.assertRaises(ValueError): meter_multiplier(0,5,415,415)


if __name__ == "__main__":
    unittest.main()
