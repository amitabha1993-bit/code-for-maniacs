"""Tests for Flicker Severity Checker."""
import unittest
from flicker_severity_checker import *  # noqa: F401,F403


class TestFlickerSeverityChecker(unittest.TestCase):
    def test_main(self):
        self.assertAlmostEqual(flicker([1.0]*12)['plt'],1.0)

    def test_edge(self):
        self.assertFalse(flicker([1.5]*12)['compliant'])


if __name__ == "__main__":
    unittest.main()
