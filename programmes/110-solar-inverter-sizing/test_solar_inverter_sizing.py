"""Tests for Solar Inverter Sizing Calculator."""
import unittest
from solar_inverter_sizing import *  # noqa: F401,F403


class TestSolarInverterSizing(unittest.TestCase):
    def test_main(self):
        self.assertEqual(inverter_size(6.25)['nearest_standard_kw'],5)

    def test_edge(self):
        with self.assertRaises(ValueError): inverter_size(0)


if __name__ == "__main__":
    unittest.main()
