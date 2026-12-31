import unittest
import uptime_sla_calculator as m


class TestUptimeSlaCalculator(unittest.TestCase):
    def test_overlap_merged(self):
        self.assertEqual(m.merge_windows([(10,50),(40,80),(200,210)]),[(10,80),(200,210)])
    def test_report(self):
        # 30-day period, 30 minutes down (99.9% budget is 43.2 min)
        report=m.uptime_report(0,30*86400,[(1000,2800)],target_percent=99.9)
        self.assertEqual(report["downtime_seconds"],1800)
        self.assertTrue(report["meets_target"]); self.assertGreater(report["budget_remaining_seconds"],0)
        bad=m.uptime_report(0,86400,[(0,8640)],target_percent=99.9)
        self.assertFalse(bad["meets_target"])


if __name__ == '__main__':
    unittest.main()
