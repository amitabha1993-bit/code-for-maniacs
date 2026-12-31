"""Tests for Lighting Power Density Checker."""
import unittest
from lighting_power_density import *  # noqa: F401,F403


class TestLightingPowerDensity(unittest.TestCase):
    def test_main(self):
        self.assertEqual(lpd([(10,10)],100)['lpd_w_m2'],1.0)

    def test_edge(self):
        self.assertFalse(lpd([(100,50)],100)['compliant'])


if __name__ == "__main__":
    unittest.main()
