"""Tests for Ventilation ACH Calculator."""
import unittest
from ventilation_ach_calculator import *  # noqa: F401,F403


class TestVentilationAchCalculator(unittest.TestCase):
    def test_main(self):
        self.assertEqual(ventilation(100,ach=5)['required_cmh'],500)

    def test_edge(self):
        with self.assertRaises(ValueError): ventilation(0)


if __name__ == "__main__":
    unittest.main()
