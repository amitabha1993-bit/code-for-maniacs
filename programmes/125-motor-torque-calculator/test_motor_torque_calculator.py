"""Tests for Motor Torque Calculator."""
import unittest
from motor_torque_calculator import *  # noqa: F401,F403


class TestMotorTorqueCalculator(unittest.TestCase):
    def test_main(self):
        self.assertAlmostEqual(torque(9.55,955)['torque_nm'],95.5,places=1)

    def test_edge(self):
        with self.assertRaises(ValueError): torque(15,0)


if __name__ == "__main__":
    unittest.main()
