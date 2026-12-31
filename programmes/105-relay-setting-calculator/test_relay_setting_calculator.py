"""Tests for Overcurrent Relay Setting Calculator."""
import unittest
from relay_setting_calculator import *  # noqa: F401,F403


class TestRelaySettingCalculator(unittest.TestCase):
    def test_main(self):
        r=relay_time(100,80,1000); self.assertTrue(r['operates'] and r['time_s']>0)

    def test_edge(self):
        self.assertFalse(relay_time(100,80,90)['operates'])


if __name__ == "__main__":
    unittest.main()
