"""Tests for File Age Archiver."""
import unittest
from file_age_archiver import *  # noqa: F401,F403


class TestArchiver(unittest.TestCase):
    NOW=1_800_000_000
    def test_age_rules(self):
        files=[{"path":"old.log","modified":self.NOW-200*86400,"size":5000},
               {"path":"new.log","modified":self.NOW-2*86400,"size":5000},
               {"path":"keep.pdf","modified":self.NOW-500*86400,"size":9000}]
        plan=plan_archive(files,90,now=self.NOW,keep_extensions={".pdf"})
        actions={p["path"]:p["action"] for p in plan}
        self.assertEqual(actions,{"old.log":"archive","new.log":"keep","keep.pdf":"keep"})
    def test_report(self):
        plan=plan_archive([{"path":"a","modified":0,"size":2_000_000}],now=self.NOW)
        report=retention_report(plan)
        self.assertEqual(report["archive_count"],1); self.assertEqual(report["archive_mb"],2.0)


if __name__=="__main__":
    unittest.main()
