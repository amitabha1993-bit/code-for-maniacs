"""Tests for Tender Price Escalation (PVC Formula)."""
import unittest
from tender_price_escalation import *  # noqa: F401,F403


class TestTenderPriceEscalation(unittest.TestCase):
    def test_main(self):
        r=price_variation(100000,[(100,100,110)]); self.assertAlmostEqual(r['adjusted_value'],110000.0)

    def test_edge(self):
        with self.assertRaises(ValueError): price_variation(1000,[(60,100,110),(60,100,110)])


if __name__ == "__main__":
    unittest.main()
