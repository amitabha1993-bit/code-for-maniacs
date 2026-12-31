"""Tests for RCD Trip Checker."""
import unittest
from rcd_trip_checker import *  # noqa: F401,F403


class TestRcdTripChecker(unittest.TestCase):
    def test_main(self):
        self.assertTrue(check_rcd(30,100)['ok'])

    def test_edge(self):
        self.assertFalse(check_rcd(300,500)['ok'])


if __name__ == "__main__":
    unittest.main()
