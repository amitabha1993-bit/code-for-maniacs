"""Tests for Cron Expression Parser."""
import unittest
from cron_expression_parser import *  # noqa: F401,F403


from datetime import datetime
class TestCron(unittest.TestCase):
    def test_daily_time(self):
        c=CronExpression("30 9 * * *")
        self.assertEqual(c.next_after(datetime(2026,12,31,9,0)),datetime(2026,12,31,9,30))
        self.assertEqual(c.next_after(datetime(2026,12,31,9,30)),datetime(2027,1,1,9,30))
    def test_weekday_and_step(self):
        c=CronExpression("*/15 * * * 1-5")  # Mon-Fri
        nxt=c.next_after(datetime(2027,1,1,23,50))  # Friday night -> Monday
        self.assertEqual(nxt.weekday(),0)
        self.assertTrue(CronExpression("0 0 1 1 *").matches(datetime(2027,1,1,0,0)))
    def test_invalid(self):
        with self.assertRaises(ValueError): CronExpression("99 * * * *")


if __name__=="__main__":
    unittest.main()
