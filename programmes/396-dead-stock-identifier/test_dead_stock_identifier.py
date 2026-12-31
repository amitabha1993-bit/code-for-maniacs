"""Tests for 396 Dead Stock Identifier."""
import unittest

from dead_stock_identifier import dead_stock
class T(unittest.TestCase):
    def test_flags(self):
        items = [{"sku":"A","stock_qty":10,"unit_cost":100,"days_since_last_sale":200},
                 {"sku":"B","stock_qty":5,"unit_cost":100,"days_since_last_sale":10},
                 {"sku":"C","stock_qty":0,"unit_cost":100,"days_since_last_sale":500}]
        r = dead_stock(items); self.assertEqual(r["count"], 1); self.assertEqual(r["total_locked_value"], 1000.0)
    def test_none_dead(self):
        self.assertEqual(dead_stock([{"sku":"A","stock_qty":1,"unit_cost":1,"days_since_last_sale":1}])["count"], 0)


if __name__ == "__main__":
    unittest.main()
