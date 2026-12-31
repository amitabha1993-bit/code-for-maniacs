"""Tests for 394 Stock Valuation (FIFO)."""
import unittest

from stock_valuation_fifo import fifo_issue
class T(unittest.TestCase):
    def test_fifo(self):
        r = fifo_issue([{"qty":10,"rate":100},{"qty":10,"rate":120}], 15)
        self.assertEqual(r["issue_cost"], 1600.0); self.assertEqual(r["closing_value"], 600.0)
    def test_insufficient(self):
        with self.assertRaises(ValueError): fifo_issue([{"qty":1,"rate":10}], 5)


if __name__ == "__main__":
    unittest.main()
