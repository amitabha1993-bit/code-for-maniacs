"""Tests for Power Factor Penalty / Incentive."""
import unittest
from power_factor_penalty import *  # noqa: F401,F403


class TestPowerFactorPenalty(unittest.TestCase):
    def test_main(self):
        self.assertEqual(pf_penalty(0.95,100000)['amount'],0.0)

    def test_edge(self):
        self.assertEqual(pf_penalty(0.85,100000)['type'],'penalty')


if __name__ == "__main__":
    unittest.main()
