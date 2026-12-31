"""Tests for CSV Data Profiler."""
import unittest
from csv_data_profiler import *  # noqa: F401,F403


class TestProfiler(unittest.TestCase):
    CSV="name,age,score,city\nAmit,34,9.5,Kolkata\nRiya,28,8.0,Delhi\nBob,,7.5,Kolkata\n"
    def test_profile(self):
        p=profile_csv(self.CSV)
        self.assertEqual(p["rows"],3)
        self.assertEqual(p["columns"]["age"]["type"],"integer")
        self.assertEqual(p["columns"]["age"]["nulls"],1)
        self.assertEqual(p["columns"]["score"]["type"],"float")
        self.assertEqual(p["columns"]["city"]["top_values"][0],("Kolkata",2))
    def test_numeric_stats(self):
        p=profile_csv(self.CSV)
        self.assertEqual(p["columns"]["age"]["max"],34.0)
        self.assertAlmostEqual(p["columns"]["age"]["mean"],31.0)


if __name__=="__main__":
    unittest.main()
