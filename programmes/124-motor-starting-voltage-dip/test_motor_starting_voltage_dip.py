"""Tests for Motor Starting Voltage Dip."""
import unittest
from motor_starting_voltage_dip import *  # noqa: F401,F403


class TestMotorStartingVoltageDip(unittest.TestCase):
    def test_main(self):
        self.assertLess(voltage_dip(55,1000,method='star-delta')['dip_percent'], voltage_dip(55,1000)['dip_percent'])

    def test_edge(self):
        with self.assertRaises(ValueError): voltage_dip(55,1000,method='x')


if __name__ == "__main__":
    unittest.main()
