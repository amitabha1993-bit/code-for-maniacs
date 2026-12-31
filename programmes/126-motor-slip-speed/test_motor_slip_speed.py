"""Tests for Motor Slip & Synchronous Speed."""
import unittest
from motor_slip_speed import *  # noqa: F401,F403


class TestMotorSlipSpeed(unittest.TestCase):
    def test_main(self):
        self.assertEqual(slip(4,rotor_rpm=1500)['slip_percent'],0.0)

    def test_edge(self):
        self.assertAlmostEqual(slip(2,slip_percent=2)['rotor_rpm'],2940.0)


if __name__ == "__main__":
    unittest.main()
