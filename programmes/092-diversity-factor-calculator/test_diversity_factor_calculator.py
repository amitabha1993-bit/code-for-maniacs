"""Tests for Diversity Factor Calculator."""
import unittest
from diversity_factor_calculator import *  # noqa: F401,F403


class TestDiversityFactorCalculator(unittest.TestCase):
    def test_main(self):
        self.assertAlmostEqual(diversity([50,50],80)['diversity_factor'],1.25)

    def test_edge(self):
        with self.assertRaises(ValueError): diversity([10],20)


if __name__ == "__main__":
    unittest.main()
