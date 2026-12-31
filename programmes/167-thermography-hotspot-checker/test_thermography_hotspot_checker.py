"""Tests for Thermography Hotspot Checker."""
import unittest
from thermography_hotspot_checker import *  # noqa: F401,F403


class TestThermographyHotspotChecker(unittest.TestCase):
    def test_main(self):
        self.assertEqual(hotspot(40,40)['severity'],'normal')

    def test_edge(self):
        self.assertEqual(hotspot(90,50)['severity'],'severe')


if __name__ == "__main__":
    unittest.main()
