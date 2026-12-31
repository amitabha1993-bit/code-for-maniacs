"""Tests for Calendar Conflict Detector."""
import unittest
from calendar_conflict_detector import *  # noqa: F401,F403


from datetime import datetime
class TestCalendar(unittest.TestCase):
    def setUp(self):
        d=datetime(2027,1,1)
        self.events=[{"title":"A","start":d.replace(hour=9),"end":d.replace(hour=10)},
                     {"title":"B","start":d.replace(hour=9,minute=30),"end":d.replace(hour=11)},
                     {"title":"C","start":d.replace(hour=13),"end":d.replace(hour=14)}]
        self.d=d
    def test_conflicts(self):
        c=find_conflicts(self.events)
        self.assertEqual(len(c),1); self.assertEqual(c[0]["overlap_minutes"],30)
    def test_free_slots(self):
        slots=free_slots(self.events,self.d.replace(hour=8),self.d.replace(hour=17),30)
        minutes=[s["minutes"] for s in slots]
        self.assertIn(60,minutes); self.assertIn(180,minutes)


if __name__=="__main__":
    unittest.main()
