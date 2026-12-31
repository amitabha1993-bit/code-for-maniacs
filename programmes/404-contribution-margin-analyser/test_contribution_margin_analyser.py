"""Tests for 404 Contribution Margin Analyser (Multi-Product)."""
import unittest

from contribution_margin_analyser import contribution_analysis
class T(unittest.TestCase):
    def test_mix(self):
        products = [{"name":"A","units":100,"price":500,"variable_cost":300},
                    {"name":"B","units":50,"price":1000,"variable_cost":600}]
        r = contribution_analysis(products, 30000)  # contrib 20000+20000
        self.assertEqual(r["total_contribution"], 40000.0); self.assertEqual(r["profit"], 10000.0)
        self.assertEqual(r["weighted_cm_ratio_pct"], 40.0)
    def test_break_even_revenue(self):
        r = contribution_analysis([{"name":"A","units":10,"price":100,"variable_cost":50}], 500)
        self.assertEqual(r["break_even_revenue"], 1000.0)


if __name__ == "__main__":
    unittest.main()
