"""Tests for 401 Bulk Pricing Tier Engine."""
import unittest

from bulk_pricing_tier_engine import tier_price
class T(unittest.TestCase):
    TIERS = [(1,100),(50,90),(200,75)]
    def test_tier(self):
        r = tier_price(self.TIERS, 60)
        self.assertEqual(r["unit_price"], 90); self.assertEqual(r["total"], 5400.0)
        self.assertEqual(r["units_to_next_tier"], 140)
    def test_top_tier(self):
        self.assertIsNone(tier_price(self.TIERS, 500)["next_tier_at"])


if __name__ == "__main__":
    unittest.main()
