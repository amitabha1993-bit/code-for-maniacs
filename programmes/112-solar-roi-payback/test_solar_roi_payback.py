"""Tests for Solar ROI & Payback Calculator."""
import unittest
from solar_roi_payback import *  # noqa: F401,F403


class TestSolarRoiPayback(unittest.TestCase):
    def test_main(self):
        r=solar_roi(100000,10000,rate=10,escalation=0,degradation=0); self.assertEqual(r['payback_years'],1)

    def test_edge(self):
        with self.assertRaises(ValueError): solar_roi(100,1000,subsidy=100)


if __name__ == "__main__":
    unittest.main()
