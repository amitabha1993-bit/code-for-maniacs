"""Tests for Earthing Strip Sizing Calculator."""
import unittest
from earthing_strip_sizing import *  # noqa: F401,F403


class TestEarthingStripSizing(unittest.TestCase):
    def test_main(self):
        r=strip_size(15900,1.0,'copper'); self.assertAlmostEqual(r['required_mm2'],100.0)

    def test_edge(self):
        with self.assertRaises(ValueError): strip_size(1000,material='steel')


if __name__ == "__main__":
    unittest.main()
