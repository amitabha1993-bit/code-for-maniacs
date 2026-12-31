"""Tests for Backup Rotation Planner."""
import unittest
from backup_rotation_planner import *  # noqa: F401,F403


from datetime import datetime,timedelta
class TestRotation(unittest.TestCase):
    def test_keeps_recent_and_monthly(self):
        base=datetime(2027,3,31)
        backups=[{"name":f"b{i}","created":base-timedelta(days=i)} for i in range(90)]
        plan=plan_rotation(backups,keep_daily=7,keep_weekly=4,keep_monthly=3)
        self.assertEqual(plan["b0"]["action"],"keep")
        summary=rotation_summary(plan)
        self.assertEqual(summary["keep"]+summary["delete"],90)
        self.assertLess(summary["keep"],30)
    def test_old_backup_deleted(self):
        base=datetime(2027,3,31)
        backups=[{"name":f"b{i}","created":base-timedelta(days=i)} for i in range(90)]
        plan=plan_rotation(backups,keep_daily=3,keep_weekly=2,keep_monthly=1)
        self.assertEqual(plan["b89"]["action"],"delete")


if __name__=="__main__":
    unittest.main()
