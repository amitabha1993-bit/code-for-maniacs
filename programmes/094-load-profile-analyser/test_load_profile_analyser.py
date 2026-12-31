"""Tests for Load Profile Analyser."""
import unittest
from load_profile_analyser import *  # noqa: F401,F403


class TestLoadProfileAnalyser(unittest.TestCase):
    def test_main(self):
        r=analyse_profile([10]*24); self.assertEqual(r['energy_kwh'],240)

    def test_edge(self):
        with self.assertRaises(ValueError): analyse_profile([10]*12)


if __name__ == "__main__":
    unittest.main()
