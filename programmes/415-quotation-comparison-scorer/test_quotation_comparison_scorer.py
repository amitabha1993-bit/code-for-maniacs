"""Tests for 415 Quotation Comparison Scorer."""
import unittest

from quotation_comparison_scorer import compare_quotations
class T(unittest.TestCase):
    def test_cheaper_faster_wins(self):
        quotes = [{"vendor":"A","price":100000,"delivery_days":10,"warranty_months":12,"payment_term_days":30},
                  {"vendor":"B","price":120000,"delivery_days":20,"warranty_months":12,"payment_term_days":30}]
        r = compare_quotations(quotes); self.assertEqual(r[0]["vendor"], "A"); self.assertEqual(r[0]["score"], 100.0)
    def test_bad_weights(self):
        with self.assertRaises(ValueError):
            compare_quotations([{"vendor":"A","price":1,"delivery_days":1,"warranty_months":1,"payment_term_days":1}],
                               {"price":10,"delivery":10,"warranty":10,"payment_terms":10})


if __name__ == "__main__":
    unittest.main()
