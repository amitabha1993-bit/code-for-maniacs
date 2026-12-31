"""Tests for 361 EMI Amortisation Schedule Generator."""
import unittest

from emi_amortisation_schedule import emi_schedule
class T(unittest.TestCase):
    def test_schedule_closes(self):
        r = emi_schedule(120000, 12, 12)
        self.assertEqual(len(r["schedule"]), 12); self.assertEqual(r["schedule"][-1]["closing"], 0.0)
        self.assertAlmostEqual(r["emi"], 10661.85, places=2)
    def test_zero_rate(self):
        r = emi_schedule(12000, 0, 12); self.assertEqual(r["total_interest"], 0.0); self.assertEqual(r["emi"], 1000.0)


if __name__ == "__main__":
    unittest.main()
