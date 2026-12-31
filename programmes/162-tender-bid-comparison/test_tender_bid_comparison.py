"""Tests for Tender Bid Comparison (L1 Finder)."""
import unittest
from tender_bid_comparison import *  # noqa: F401,F403


class TestTenderBidComparison(unittest.TestCase):
    def test_main(self):
        self.assertEqual(compare_bids({'A':90,'B':100},100)['l1'],'A')

    def test_edge(self):
        with self.assertRaises(ValueError): compare_bids({'A':90},100)


if __name__ == "__main__":
    unittest.main()
