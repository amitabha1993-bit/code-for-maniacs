"""Tests for Motor Efficiency Savings Calculator."""
import unittest
from motor_efficiency_savings import *  # noqa: F401,F403


class TestMotorEfficiencySavings(unittest.TestCase):
    def test_main(self):
        self.assertGreater(motor_savings(30,0.85,0.92)['saved_kwh'],0)

    def test_edge(self):
        with self.assertRaises(ValueError): motor_savings(30,0.93,0.88)


if __name__ == "__main__":
    unittest.main()
