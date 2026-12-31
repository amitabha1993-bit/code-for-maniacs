"""Tests for 383 Invoice Aging Report."""
import unittest

from invoice_aging_report import aging_report
class T(unittest.TestCase):
    def test_buckets(self):
        inv = [{"due_date":"2026-02-01","amount":1000},{"due_date":"2026-01-01","amount":2000},
               {"due_date":"2025-09-01","amount":3000}]
        r = aging_report(inv, "2026-01-15")
        self.assertEqual(r["buckets"]["current"]["amount"], 1000.0)
        self.assertEqual(r["buckets"]["1_30"]["amount"], 2000.0)
        self.assertEqual(r["buckets"]["90_plus"]["amount"], 3000.0)
        self.assertEqual(r["total_outstanding"], 6000.0)
    def test_empty(self): self.assertEqual(aging_report([], "2026-01-15")["total_outstanding"], 0.0)


if __name__ == "__main__":
    unittest.main()
