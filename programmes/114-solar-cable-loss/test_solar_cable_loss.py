"""Tests for Solar DC Cable Loss Calculator."""
import unittest
from solar_cable_loss import *  # noqa: F401,F403


class TestSolarCableLoss(unittest.TestCase):
    def test_main(self):
        self.assertTrue(dc_cable_loss(10,10,6,600)['ok'])

    def test_edge(self):
        self.assertFalse(dc_cable_loss(13,100,2.5,200)['ok'])


if __name__ == "__main__":
    unittest.main()
