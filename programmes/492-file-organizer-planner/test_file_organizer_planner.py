"""Tests for File Organizer Planner."""
import unittest
from file_organizer_planner import *  # noqa: F401,F403


class TestOrganizer(unittest.TestCase):
    def test_categorize(self):
        self.assertEqual(categorize("photo.JPG"),"Images")
        self.assertEqual(categorize("report.pdf"),"Documents")
        self.assertEqual(categorize("data.bin"),"Other")
    def test_plan_by_type_and_size(self):
        plan=plan_organize(["a.jpg","b.mp3"])
        self.assertEqual(plan[0]["new"],"Images/a.jpg")
        sized=plan_organize([{"path":"big.iso","size":200_000_000},{"path":"s.txt","size":10}],by="size")
        self.assertEqual(sized[0]["folder"],"Large"); self.assertEqual(sized[1]["folder"],"Small")
        self.assertEqual(summarize_plan(plan),{"Images":1,"Audio":1})


if __name__=="__main__":
    unittest.main()
