"""Tests for Tender Eligibility Checker."""
import unittest
from tender_eligibility_checker import *  # noqa: F401,F403


class TestTenderEligibilityChecker(unittest.TestCase):
    def test_main(self):
        self.assertTrue(eligibility(10,5,5,3,True,1)['eligible'])

    def test_edge(self):
        self.assertIn('licence', eligibility(10,5,5,3,False,1)['failed'])


if __name__ == "__main__":
    unittest.main()
