"""Tests for Cable I2R Loss Calculator."""
import unittest
from cable_loss_calculator import *  # noqa: F401,F403


class TestCableLossCalculator(unittest.TestCase):
    def test_main(self):
        r=cable_loss(10,1000,17.5); self.assertAlmostEqual(r['loss_w'],300.0,places=0)

    def test_edge(self):
        with self.assertRaises(ValueError): cable_loss(10,10,10,'steel')


if __name__ == "__main__":
    unittest.main()
