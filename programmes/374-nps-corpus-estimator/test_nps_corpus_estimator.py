"""Tests for 374 NPS Corpus & Pension Estimator."""
import unittest

from nps_corpus_estimator import nps_estimate
class T(unittest.TestCase):
    def test_nps(self):
        r = nps_estimate(10000, 30); self.assertEqual(r["years"], 30); self.assertGreater(r["monthly_pension"], 0)
    def test_too_old(self):
        with self.assertRaises(ValueError): nps_estimate(10000, 60)


if __name__ == "__main__":
    unittest.main()
