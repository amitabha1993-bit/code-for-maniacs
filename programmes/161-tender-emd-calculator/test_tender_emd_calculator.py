"""Tests for Tender EMD & Security Deposit Calculator."""
import unittest
from tender_emd_calculator import *  # noqa: F401,F403


class TestTenderEmdCalculator(unittest.TestCase):
    def test_main(self):
        self.assertEqual(emd(1000000)['emd'],20000.0)

    def test_edge(self):
        self.assertEqual(emd(1000000,msme=True)['emd'],0)


if __name__ == "__main__":
    unittest.main()
