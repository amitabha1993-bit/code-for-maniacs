"""Tests for Chiller COP / IPLV Calculator."""
import unittest
from chiller_cop_calculator import *  # noqa: F401,F403


class TestChillerCopCalculator(unittest.TestCase):
    def test_main(self):
        self.assertEqual(chiller_cop(100,20)['cop'],5.0)

    def test_edge(self):
        with self.assertRaises(ValueError): chiller_cop(100,0)


if __name__ == "__main__":
    unittest.main()
