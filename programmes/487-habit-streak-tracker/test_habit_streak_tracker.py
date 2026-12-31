"""Tests for Habit Streak Tracker."""
import unittest
from habit_streak_tracker import *  # noqa: F401,F403


from datetime import date,timedelta
class TestHabit(unittest.TestCase):
    def setUp(self):
        self.h=HabitTracker()
        for i in [0,1,2,4,5,6]:
            self.h.log("read",date(2027,1,1)+timedelta(days=i))
    def test_streaks(self):
        self.assertEqual(self.h.current_streak("read",date(2027,1,7)),3)
        self.assertEqual(self.h.best_streak("read"),3)
    def test_rate_and_summary(self):
        self.assertAlmostEqual(self.h.completion_rate("read",date(2027,1,1),date(2027,1,7)),6/7,places=3)
        self.assertEqual(self.h.weekly_summary("read",date(2027,1,7))["done"],6)


if __name__=="__main__":
    unittest.main()
