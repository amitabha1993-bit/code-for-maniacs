"""Tests for 397 FEFO Batch Picker (Expiry-First)."""
import unittest

from fefo_batch_picker import fefo_pick
class T(unittest.TestCase):
    def test_fefo_order_and_expired(self):
        batches = [{"batch":"B2","qty":10,"expiry":"2026-06-01"},{"batch":"B1","qty":10,"expiry":"2026-03-01"},
                   {"batch":"OLD","qty":50,"expiry":"2025-01-01"}]
        r = fefo_pick(batches, 15, "2026-01-01")
        self.assertEqual(r["picks"][0]["batch"], "B1"); self.assertEqual(r["expired_batches_skipped"], ["OLD"])
    def test_shortfall(self):
        r = fefo_pick([{"batch":"B1","qty":5,"expiry":"2027-01-01"}], 20, "2026-01-01")
        self.assertEqual(r["shortfall"], 15)


if __name__ == "__main__":
    unittest.main()
