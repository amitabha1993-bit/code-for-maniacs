"""Tests for 395 Stock Valuation (Weighted Average)."""
import unittest

from stock_valuation_weighted_average import weighted_average
class T(unittest.TestCase):
    def test_average(self):
        tx = [{"type":"receipt","qty":10,"rate":100},{"type":"receipt","qty":10,"rate":120},
              {"type":"issue","qty":5}]
        r = weighted_average(tx)
        self.assertEqual(r["issue_costs"], [550.0]); self.assertEqual(r["avg_rate"], 110.0)
    def test_over_issue(self):
        with self.assertRaises(ValueError): weighted_average([{"type":"issue","qty":1}])


if __name__ == "__main__":
    unittest.main()
