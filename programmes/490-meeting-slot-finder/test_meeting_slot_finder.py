"""Tests for Meeting Slot Finder."""
import unittest
from meeting_slot_finder import *  # noqa: F401,F403


from datetime import datetime
class TestSlotFinder(unittest.TestCase):
    def test_avoids_busy(self):
        mon=datetime(2027,1,4,9,0)  # Monday
        cal1=[{"start":mon,"end":mon.replace(hour=10)}]
        cal2=[{"start":mon.replace(hour=11),"end":mon.replace(hour=12)}]
        slots=find_slots([cal1,cal2],60,mon,mon.replace(hour=17))
        self.assertEqual(slots[0]["start"],mon.replace(hour=10))
    def test_weekend_skipped(self):
        sat=datetime(2027,1,2,9,0)  # Saturday
        slots=find_slots([],60,sat,sat.replace(day=4,hour=17))
        self.assertTrue(all(s["start"].weekday()<5 for s in slots))
        self.assertEqual(slots[0]["start"].weekday(),0)


if __name__=="__main__":
    unittest.main()
