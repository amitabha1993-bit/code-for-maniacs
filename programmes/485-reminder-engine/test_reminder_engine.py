"""Tests for Reminder Engine."""
import unittest
from reminder_engine import *  # noqa: F401,F403


from datetime import datetime
class TestReminder(unittest.TestCase):
    def test_due_and_snooze(self):
        e=ReminderEngine(); rid=e.add("Call",datetime(2027,1,1,9,0))
        e.add("Later",datetime(2027,1,1,18,0))
        self.assertEqual([r["title"] for r in e.due(datetime(2027,1,1,10,0))],["Call"])
        e.snooze(rid,120,datetime(2027,1,1,10,0))
        self.assertEqual(e.due(datetime(2027,1,1,11,0)),[])
    def test_recurring_complete_advances(self):
        e=ReminderEngine(); rid=e.add("Water",datetime(2027,1,1,9,0),"daily")
        e.complete(rid,now=datetime(2027,1,1,10,0))
        self.assertEqual(e.reminders[rid]["at"],datetime(2027,1,2,9,0))
        self.assertFalse(e.reminders[rid]["done"])
    def test_one_off_complete(self):
        e=ReminderEngine(); rid=e.add("Once",datetime(2027,1,1,9,0))
        e.complete(rid); self.assertTrue(e.reminders[rid]["done"])


if __name__=="__main__":
    unittest.main()
