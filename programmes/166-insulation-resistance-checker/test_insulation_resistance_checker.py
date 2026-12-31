"""Tests for Insulation Resistance Checker."""
import unittest
from insulation_resistance_checker import *  # noqa: F401,F403


class TestInsulationResistanceChecker(unittest.TestCase):
    def test_main(self):
        self.assertTrue(ir_check(50)['acceptable'])

    def test_edge(self):
        self.assertFalse(ir_check(0.5,rated_kv=11)['acceptable'])


if __name__ == "__main__":
    unittest.main()
