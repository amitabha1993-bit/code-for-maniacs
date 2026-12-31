"""Tests for Motor Rewinding vs Replace Decision."""
import unittest
from motor_rewinding_cost import *  # noqa: F401,F403


class TestMotorRewindingCost(unittest.TestCase):
    def test_main(self):
        self.assertEqual(rewind_decision(5000,100000,5)['recommendation'],'rewind')

    def test_edge(self):
        self.assertEqual(rewind_decision(90000,100000,100,hours=8000,years=10)['recommendation'],'replace')


if __name__ == "__main__":
    unittest.main()
