"""Tests for Voltage Unbalance Checker."""
import unittest
from unbalanced_voltage_checker import *  # noqa: F401,F403


class TestUnbalancedVoltageChecker(unittest.TestCase):
    def test_main(self):
        self.assertEqual(voltage_unbalance(400,400,400)['unbalance_percent'],0.0)

    def test_edge(self):
        self.assertEqual(voltage_unbalance(400,400,340)['status'],'investigate')


if __name__ == "__main__":
    unittest.main()
