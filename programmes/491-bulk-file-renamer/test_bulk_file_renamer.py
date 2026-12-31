"""Tests for Bulk File Renamer."""
import unittest
from bulk_file_renamer import *  # noqa: F401,F403


class TestRenamer(unittest.TestCase):
    def test_pattern_and_numbering(self):
        plan=plan_rename(["a.jpg","b.jpg"],"img_{n:03d}{ext}")
        self.assertEqual([p["new"] for p in plan],["img_001.jpg","img_002.jpg"])
    def test_collisions_resolved(self):
        plan=plan_rename(["x/a.jpg","x/b.jpg"],"same{ext}")
        self.assertNotEqual(plan[0]["new"],plan[1]["new"])
    def test_slugify_and_dry_run(self):
        self.assertEqual(slugify_filename("My Photo (1).JPG"),"my-photo-1.jpg")
        results=apply_plan(plan_rename(["a.jpg"],"b{ext}"),dry_run=True)
        self.assertEqual(results[0]["status"],"would rename")


if __name__=="__main__":
    unittest.main()
