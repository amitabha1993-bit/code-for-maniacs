"""Tests for Selective Coordination Margin Checker."""
import unittest
from selective_coordination_margin import *  # noqa: F401,F403


class TestSelectiveCoordinationMargin(unittest.TestCase):
    def test_main(self):
        self.assertTrue(coordination(200,100,0.4,0.1)['selective'])

    def test_edge(self):
        self.assertFalse(coordination(125,100,0.12,0.1)['selective'])


if __name__ == "__main__":
    unittest.main()
