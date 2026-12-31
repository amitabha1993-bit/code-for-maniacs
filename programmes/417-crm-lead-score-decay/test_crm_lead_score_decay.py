"""Tests for 417 CRM Lead Score with Recency Decay."""
import unittest

from crm_lead_score_decay import lead_score
class T(unittest.TestCase):
    def test_hot_fresh(self):
        r = lead_score(40, 40, 0); self.assertEqual(r["band"], "hot"); self.assertEqual(r["decayed_score"], 80.0)
    def test_decay_halves(self):
        r = lead_score(40, 40, 30); self.assertEqual(r["decayed_score"], 40.0); self.assertEqual(r["band"], "warm")


if __name__ == "__main__":
    unittest.main()
