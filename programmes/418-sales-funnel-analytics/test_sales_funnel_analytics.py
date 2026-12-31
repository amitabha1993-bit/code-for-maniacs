"""Tests for 418 Sales Funnel Analytics."""
import unittest

from sales_funnel_analytics import funnel_analytics
class T(unittest.TestCase):
    def test_funnel(self):
        r = funnel_analytics([("leads",1000),("qualified",400),("proposals",100),("won",25)],
                             won_deals=25, won_revenue=2500000,
                             open_pipeline=[(1000000,50),(500000,20)])
        self.assertEqual(r["overall_conversion_pct"], 2.5)
        self.assertEqual(r["average_deal_size"], 100000.0)
        self.assertEqual(r["weighted_pipeline"], 600000.0)
    def test_stage_conversion(self):
        r = funnel_analytics([("leads",200),("qualified",50)], 0, 0)
        self.assertEqual(r["stage_conversions"][0]["conversion_pct"], 25.0)


if __name__ == "__main__":
    unittest.main()
