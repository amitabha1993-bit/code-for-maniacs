"""Tests for Voltage Sag / Swell Classifier."""
import unittest
from power_quality_sag_swell import *  # noqa: F401,F403


class TestPowerQualitySagSwell(unittest.TestCase):
    def test_main(self):
        self.assertEqual(sag_swell(100,1)['event'],'normal')

    def test_edge(self):
        self.assertEqual(sag_swell(120,2)['event'],'swell')


if __name__ == "__main__":
    unittest.main()
