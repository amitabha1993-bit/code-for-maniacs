"""Tests for Cable Derating Calculator."""
import unittest
from cable_derating_calculator import *  # noqa: F401,F403


class TestCableDeratingCalculator(unittest.TestCase):
    def test_main(self):
        self.assertEqual(derate(100,30,1)['derated_ampacity_a'],100.0)

    def test_edge(self):
        self.assertLess(derate(100,50,4)['derated_ampacity_a'],70)


if __name__ == "__main__":
    unittest.main()
